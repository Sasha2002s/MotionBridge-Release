"""Offline release and failure-path checks. No signing or network access."""
from contextlib import redirect_stdout
from copy import deepcopy
import hashlib
from io import BytesIO, StringIO
import json
import plistlib
import struct
import unittest
from unittest.mock import patch
from zipfile import ZipFile

import altstore as feed


def executable():
    # Minimal Mach-O with a synthetic XML entitlement slot for the extension.
    payload = plistlib.dumps({"com.apple.security.application-groups": ["group.example"]})
    signature = struct.pack(">7I", 0xfade0cc0, 28+len(payload), 1, 5, 20,
                            0xfade7171, 8+len(payload)) + payload
    header = struct.pack("<8I", 0xfeedfacf, 0x100000c, 0, 2, 1, 16, 0, 0)
    return header + struct.pack("<4I", 29, 16, 48, len(signature)) + signature


def ipa(bundle, version):
    buffer = BytesIO()
    with ZipFile(buffer, "w") as archive:
        for folder, suffix in [("", ""), ("PlugIns/Example.appex/", ".Example")]:
            prefix = "Payload/Test.app/" + folder
            info = dict(CFBundleIdentifier=bundle+suffix, CFBundleExecutable="Example",
                        CFBundleShortVersionString=version, CFBundleVersion="22",
                        MinimumOSVersion="17.0")
            if suffix:
                info["NSCameraUsageDescription"] = "Example permission"
            archive.writestr(prefix + "Info.plist", plistlib.dumps(info))
            archive.writestr(prefix + "Example", executable() if suffix else
                             struct.pack("<10I", 0xfeedfacf, 0x100000c, 0, 2, 1, 8, 0, 0, 42, 8))
    return buffer.getvalue()


class SourceTests(unittest.TestCase):
    def setUp(self):
        self.base = json.loads(feed.SOURCE.read_bytes())
        feed.validate(self.base)
        self.name, self.identifier = next(iter(feed.EDITIONS.items()))
        self.data = ipa(self.identifier, "9.999")
        self.asset = dict(name=self.name, browser_download_url=feed.DOWNLOAD+"v9.999/"+self.name,
                          size=len(self.data), state="uploaded",
                          digest="sha256:" + hashlib.sha256(self.data).hexdigest())
        self.release = dict(tag_name="v9.999", published_at="2099-01-01T00:00:00Z",
                            draft=False, prerelease=False, assets=[self.asset])

    def run_update(self, source):
        with patch.object(feed, "fetch", return_value=self.data), redirect_stdout(StringIO()):
            return feed.update(deepcopy(source), self.release)

    def test_prepend_preserve_replay_and_extension(self):
        result = self.run_update(self.base)
        first, second = result["apps"]
        self.assertEqual(second, self.base["apps"][1])
        self.assertEqual(first["versions"][1:], self.base["apps"][0]["versions"])
        self.assertEqual(first["versions"][0]["buildVersion"], "22")
        self.assertEqual(first["appPermissions"], {
            "entitlements": ["com.apple.security.application-groups"],
            "privacy": {"NSCameraUsageDescription": "Example permission"}})
        self.assertEqual(self.run_update(result), result)

    def test_backfill(self):
        self.release["published_at"] = "2001-01-01T00:00:00Z"
        app = self.run_update(self.base)["apps"][0]
        self.assertEqual(app["versions"][:-1], self.base["apps"][0]["versions"])
        self.assertEqual(app["appPermissions"], self.base["apps"][0]["appPermissions"])

    def test_wrong_edition(self):
        with self.assertRaisesRegex(ValueError, "edition"):
            feed.inspect_ipa(self.data, list(feed.EDITIONS.values())[1])

    def test_reject_bad_digest(self):
        self.asset["digest"] = "sha256:" + "0"*64
        with self.assertRaisesRegex(ValueError, "digest"):
            self.run_update(self.base)

    def test_reject_changed_bytes_for_existing_version(self):
        existing = self.run_update(self.base)
        existing["apps"][0]["versions"][0]["sha256"] = "0"*64
        with self.assertRaisesRegex(ValueError, "changed"):
            self.run_update(existing)

    def test_duplicate_and_invalid_version(self):
        versions = self.base["apps"][0]["versions"]
        versions.append(versions[0])
        with self.assertRaises(ValueError):
            feed.validate(self.base)
        versions.pop()
        versions[0]["size"] = 0
        with self.assertRaises(ValueError):
            feed.validate(self.base)

    def test_reject_draft_or_prerelease(self):
        for flag in ("draft", "prerelease"):
            with self.subTest(flag=flag), self.assertRaises(ValueError):
                feed.update(self.base, dict(self.release, **{flag: True}))
