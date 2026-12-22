"""Build the MotionBridge AltStore Classic feed from published GitHub assets (Python 3.11+)."""
import argparse
from datetime import datetime
import hashlib
from io import BytesIO
import json
from pathlib import Path
import plistlib
import re
import struct
from urllib.request import Request, urlopen
from zipfile import ZipFile

REPO = "Sasha2002s/MotionBridge-Release"
WEB = "https://sasha2002s.github.io/MotionBridge/"
ICON = WEB + "assets/icon.png"
DOWNLOAD = f"https://github.com/{REPO}/releases/download/"
SOURCE = Path(__file__).resolve().parents[1] / "altstore.json"
EDITIONS = {
    "MotionBridge-iOS.ipa": "com.saschagermanyak.MotionBridge.Standard",
    "MotionBridge-Pro-iOS.ipa": "com.saschagermanyak.MotionBridge",
}
TAG = r"v?[0-9]+(?:\.[0-9]+){1,3}"
NUMBER = r"[0-9]+(?:\.[0-9]+){0,3}"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def fetch(url, limit):
    with urlopen(Request(url, headers={"User-Agent": "MotionBridge-AltStore"}), timeout=90) as r:
        require(r.status == 200 and r.url.startswith("https://"), "Unexpected download response")
        data = r.read(limit + 1)
    require(0 < len(data) <= limit, "Unexpected download size")
    return data


def part(data, offset, length):
    require(0 <= offset <= offset + length <= len(data), "Truncated executable")
    return data[offset:offset + length]


def entitlement_keys(data):
    obj = plistlib.loads(bytes(data))
    require(isinstance(obj, dict), "Invalid entitlement plist")
    return set(obj)


def signed_keys(signature):
    # LC_CODE_SIGNATURE points at a big-endian SuperBlob. Read the actual
    # entitlement slot, never infer capabilities from a provisioning profile.
    magic, length, count = struct.unpack_from(">III", signature)
    require(magic == 0xfade0cc0 and 12 + count * 8 <= length <= len(signature),
            "Invalid code signature")
    slots = {}
    for i in range(count):
        slot, offset = struct.unpack_from(">II", signature, 12 + 8*i)
        if slot in (5, 7):
            kind, size = struct.unpack_from(">II", signature, offset)
            require(slot not in slots and kind == {5: 0xfade7171, 7: 0xfade7172}[slot]
                    and size >= 8 and offset + size <= length, "Malformed entitlement slot")
            slots[slot] = signature[offset+8:offset+size]
    require(7 not in slots or 5 in slots, "DER-only entitlements need manual inspection")
    return entitlement_keys(slots[5]) if 5 in slots else set()


def macho_keys(data, *, thin=False):
    # iOS arm64, optionally packaged in a universal Mach-O.
    magic = bytes(data[:4])
    if not thin and magic in (b"\xca\xfe\xba\xbe", b"\xca\xfe\xba\xbf"):
        count, = struct.unpack_from(">I", data, 4)
        require(0 < count <= 32, "Invalid architecture count")
        wide = magic[-1] == 0xbf
        keys = set()
        for i in range(count):
            offset, length = struct.unpack_from(">QQ" if wide else ">II", data,
                                                16 + i * (32 if wide else 20))
            keys.update(macho_keys(part(data, offset, length), thin=True))
        return keys
    require(magic == b"\xcf\xfa\xed\xfe", "Expected a 64-bit iOS executable")
    filetype, count, size = struct.unpack_from("<III", data, 12)
    require(filetype == 2 and 0 < count <= size // 8 and 32 + size <= len(data),
            "Invalid Mach-O header")
    keys = set()
    offset = 32
    sections = {}
    for _ in range(count):
        cmd, length = struct.unpack_from("<II", data, offset)
        require(length >= 8 and offset + length <= 32 + size, "Malformed load command")
        if cmd == 0x1d:  # LC_CODE_SIGNATURE
            require(length >= 16, "Short signature command")
            keys.update(signed_keys(part(data, *struct.unpack_from("<II", data, offset+8))))
        if cmd == 0x19:  # LC_SEGMENT_64, including unsigned embedded entitlements
            n, = struct.unpack_from("<I", data, offset+64)
            require(72 + n*80 == length, "Invalid section table")
            for i in range(n):
                base = offset + 72 + 80*i
                name = bytes(data[base:base+16]).rstrip(b"\0")
                if name in (b"__entitlements", b"__ents_der"):
                    length_bytes, start = struct.unpack_from("<QI", data, base+40)
                    sections[name] = part(data, start, length_bytes)
        offset += length
    require(offset == 32 + size, "Invalid load command table")
    require(b"__ents_der" not in sections or b"__entitlements" in sections,
            "DER-only section needs manual inspection")
    if b"__entitlements" in sections:
        keys.update(entitlement_keys(bytes(sections[b"__entitlements"]).rstrip(b"\0")))
    return keys


def inspect_ipa(data, expected):
    privacy, entitlements, ids = {}, set(), set()
    with ZipFile(BytesIO(data)) as archive:
        paths = archive.namelist()
        require(len(paths) == len(set(paths)), "Duplicate archive paths")
        roots = [p for p in paths if re.fullmatch(r"Payload/[^/]+\.app/Info\.plist", p)]
        require(len(roots) == 1, "Expected exactly one top-level application")
        root = roots[0].removesuffix("Info.plist")
        bundles = {p[:m.end()] for p in paths if p.startswith(root)
                   for m in re.finditer(r"\.(?:appex|app)/", p)}
        for path in sorted(bundles):
            def read(name, limit):
                info = archive.getinfo(path + name)
                require(0 < info.file_size <= limit, "Invalid bundle file size")
                return archive.read(info)

            plist = plistlib.loads(read("Info.plist", 2**20))
            identifier = plist["CFBundleIdentifier"]
            if path == root:
                require(identifier == expected, "Wrong edition or changed bundle identifier")
                main = plist
            else:
                require(identifier.startswith(expected + "."), "Unrelated extension")
            require(identifier not in ids, "Duplicate bundle identifier")
            ids.add(identifier)
            exe = plist["CFBundleExecutable"]
            require(exe and "/" not in exe and "\\" not in exe, "Invalid executable name")
            keys = macho_keys(memoryview(read(exe, 256 * 2**20)))
            entitlements.update(keys)
            for k, v in plist.items():
                if "UsageDescription" in k:
                    require(isinstance(v, str) and v.strip() and privacy.get(k, v) == v,
                            f"Missing or conflicting privacy reason for {k}")
                    privacy[k] = v
            print(identifier, plist["CFBundleShortVersionString"], plist["CFBundleVersion"],
                  "iOS", plist["MinimumOSVersion"], "entitlements", sorted(keys))
    return main, {"entitlements": sorted(entitlements), "privacy": dict(sorted(privacy.items()))}


def timestamp(value):
    dt = datetime.fromisoformat(value)
    require(dt.tzinfo is not None, "Use a timestamp with timezone")
    return dt


def identity(version):
    return version["version"], version["buildVersion"]


def validate(source):
    require(source["name"] == "MotionBridge" and source["iconURL"] == ICON
            and source["website"] == WEB and isinstance(source["news"], list), "Source metadata")
    apps = source["apps"]
    require(isinstance(apps, list) and [a["bundleIdentifier"] for a in apps] == list(EDITIONS.values()),
            "Expected Standard and Pro, in order")
    for filename, app in zip(EDITIONS, apps):
        for key in ("name", "developerName", "localizedDescription"):
            require(isinstance(app[key], str) and app[key].strip(), f"Empty app field {key}")
        require(app["iconURL"] == ICON, "Unexpected icon")
        perms = app["appPermissions"]
        keys, privacy = perms["entitlements"], perms["privacy"]
        require(isinstance(keys, list) and all(isinstance(k, str) and k for k in keys)
                and len(set(keys)) == len(keys), "Invalid entitlements")
        require(isinstance(privacy, dict) and all("UsageDescription" in k and isinstance(v, str)
                and v.strip() for k, v in privacy.items()), "Invalid privacy descriptions")
        versions = app["versions"]
        require(isinstance(versions, list) and versions, "No versions")
        seen, previous = set(), None
        for v in versions:
            for field in ("version", "buildVersion", "minOSVersion"):
                require(isinstance(v[field], str) and re.fullmatch(NUMBER, v[field]), field)
            require(identity(v) not in seen, "Duplicate version/build")
            seen.add(identity(v))
            date = timestamp(v["date"])
            require(previous is None or date < previous, "Incorrect version order")
            previous = date
            require(type(v["size"]) is int and v["size"] > 0, "Invalid IPA size")
            require(re.fullmatch("[0-9a-f]{64}", v["sha256"]), "Invalid SHA-256")
            require(v["downloadURL"] in [DOWNLOAD + prefix + v["version"] + "/" + filename
                                         for prefix in ("", "v")], "Unexpected IPA URL")


def read_asset(asset, tag, limit):
    url = DOWNLOAD + tag + "/" + asset["name"]
    require(asset["browser_download_url"] == url and asset["state"] == "uploaded",
            "Asset unavailable or wrong URL")
    data = fetch(url, limit)
    digest = hashlib.sha256(data).hexdigest()
    require(len(data) == asset["size"], "Size mismatch")
    if asset.get("digest"):
        require(asset["digest"] == "sha256:" + digest, "GitHub digest mismatch")
    return data, digest


def update(source, release):
    tag = release["tag_name"]
    require(re.fullmatch(TAG, tag) and not release["draft"] and not release["prerelease"],
            "Expected a published stable release")
    date = timestamp(release["published_at"])
    assets = {a["name"]: a for a in release["assets"]}
    require(len(assets) == len(release["assets"]), "Duplicate assets")
    ipas = {name for name in assets if name.lower().endswith(".ipa")}
    require(ipas and ipas <= EDITIONS.keys(), "Missing or unexpected IPA assets")
    sums = None
    if "SHA256SUMS.txt" in assets:
        raw, _ = read_asset(assets["SHA256SUMS.txt"], tag, 2**20)
        sums = raw.decode("utf-8-sig").splitlines()

    apps = {app["bundleIdentifier"]: app for app in source["apps"]}
    for name in sorted(ipas):
        asset = assets[name]
        data, digest = read_asset(asset, tag, 256 * 2**20)
        require(sums is not None or asset.get("digest"), "No published checksum")
        if sums is not None:
            matches = [m[1].lower() for line in sums if (m := re.fullmatch(
                r"([a-fA-F0-9]{64})\s+\*?(?:\./)?" + re.escape(name), line.strip()))]
            require(matches == [digest], "Missing, duplicate or wrong SHA256SUMS entry")

        app = apps[EDITIONS[name]]
        info, perms = inspect_ipa(data, app["bundleIdentifier"])
        version = {
            "version": info["CFBundleShortVersionString"],
            "buildVersion": info["CFBundleVersion"],
            "date": release["published_at"],
            "downloadURL": asset["browser_download_url"],
            "size": len(data),
            "sha256": digest,
            "minOSVersion": info["MinimumOSVersion"],
        }
        require(version["version"] == tag.removeprefix("v"), "IPA and tag disagree")
        versions = app["versions"]
        old = next((v for v in versions if identity(v) == identity(version)), None)
        if old is not None:
            require(all(old[k] == v for k, v in version.items()), "Published version changed")
        else:
            # Backfilling an old tag must never promote it above a newer release.
            index = sum(timestamp(v["date"]) > date for v in versions)
            versions.insert(index, version)
        if identity(versions[0]) == identity(version):
            app["appPermissions"] = perms
        print(name, len(data), digest)
    validate(source)
    return source


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tag", help="Existing stable GitHub release, e.g. v0.870")
    parser.add_argument("--check", action="store_true", help="Fail on drift without writing")
    args = parser.parse_args()
    require(re.fullmatch(TAG, args.tag), "Expected a numeric release tag")
    source = json.loads(SOURCE.read_bytes())
    validate(source)
    metadata = fetch(f"https://api.github.com/repos/{REPO}/releases/tags/{args.tag}", 2**20)
    release = json.loads(metadata)
    require(release["tag_name"] == args.tag, "Unexpected release response")
    require(fetch(ICON, 5 * 2**20).startswith(b"\x89PNG\r\n\x1a\n"), "Missing PNG icon")
    result = update(source, release)
    encoded = (json.dumps(result, indent=2, ensure_ascii=False) + "\n").encode()
    validate(json.loads(encoded))
    if SOURCE.read_bytes() == encoded:
        print("Source verified and unchanged")
    elif args.check:
        raise SystemExit("Source differs from release")
    else:
        temp = SOURCE.with_suffix(".json.tmp")
        temp.write_bytes(encoded)
        temp.replace(SOURCE)
        print("Source updated")


if __name__ == "__main__":
    main()
