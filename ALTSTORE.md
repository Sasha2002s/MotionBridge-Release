# MotionBridge for AltStore Classic

[Add to AltStore](https://sasha2002s.github.io/MotionBridge/#altstore) · [Installation guide](ios-guide/) · [Public source](https://raw.githubusercontent.com/Sasha2002s/MotionBridge-Release/main/altstore.json)

## Publish an update

1. Prepare a draft release with a numeric tag matching the app version, such as `v0.870`. Upload `MotionBridge-iOS.ipa` for Standard and `MotionBridge-Pro-iOS.ipa` for Pro. Include `SHA256SUMS.txt` with one SHA-256 entry per IPA. If it is absent, a GitHub SHA-256 digest is required for each IPA.
2. Publish the stable release after uploading the assets. [Update AltStore Classic source](https://github.com/Sasha2002s/MotionBridge-Release/actions/workflows/altstore.yml) checks the public downloads, file sizes, checksums, identifiers, app and extension permissions, and version metadata. Only editions present in the release are updated. The workflow validates the JSON before committing only a changed `altstore.json`.
3. Check the workflow result and open the public source. The newest release for each edition goes first. Classic looks for the first compatible entry and compares version and build with the installed copy. Older entries remain available. Never replace a listed IPA in place.
4. For late uploads, a missed event, or a release created by a workflow using the default GitHub token, select **Actions → Update AltStore Classic source → Run workflow** on **main** and enter the existing release tag. Repeating the same tag should produce no commit. Backfills use GitHub publication time to retain the order of later releases. Investigate mismatches before retrying.

Use Python 3.11 or newer from the repository root to run the offline tests and verify the original release against the source without writing changes.

```sh
python3 -m unittest discover -s scripts -p 'test_altstore.py'
python3 scripts/altstore.py v0.870 --check
```

The updater reads the public IPA archives without installing or signing them. It inspects 64-bit Mach-O executables, including universal packages, and stops on unsupported formats such as DER-only entitlements. Review any new identifiers or conflicting usage descriptions before publishing. See AltStore’s [source format](https://faq.altstore.io/developers/make-a-source) and [update rules](https://faq.altstore.io/developers/updating-apps).

## Real-device migration test

**Pending for both editions.** Run each checklist independently on a test device with a backup and sufficient signing slots. Record the device, OS, Classic version, edition, installed build, signing method and outcome. Keep account identifiers and pairing credentials private.

- [ ] Manually install the original 0.870 build 16 IPA through Classic using **My Apps → +**. Test Standard (`com.saschagermanyak.MotionBridge.Standard`) and Pro (`com.saschagermanyak.MotionBridge`) separately.
- [ ] Create recognizable app data, change pointer sensitivity and another preference, and pair and save a computer. Verify reconnection without another pairing code. For Pro, also change a screen setting and check the widget if installed. Record the baseline.
- [ ] Add the source in Safari using the website button. Confirm both editions appear with the expected permissions and minimum OS. On another run, test pasting the source URL in Classic.
- [ ] Keep the existing app installed. Select the same edition from the source with the same Apple Account, signing team and extension choices. Install over the existing copy if offered. If Classic shows only **Open**, record that outcome and leave migration unconfirmed until a real update is available. Stop if deletion is requested, the team changes or a duplicate app appears.
- [ ] Relaunch and reboot. Verify there is one copy of the edition, check the saved data and all recorded settings, and reconnect to the saved computer without pairing again. Refresh signing separately and verify that the version and data remain unchanged.
- [ ] When a genuine 0.871 is published, check the source lists its real build once before 0.870 for each updated edition. Confirm **My Apps** offers the update on a compatible device. Install it through Classic without downloading an IPA manually.
- [ ] Check the installed version and build against the source. Repeat the relaunch, reboot, data, settings, pairing and Pro widget checks. Record any new permission requests. Repeat with Remote AltServer on Wi-Fi with LocalDevVPN if available. Track local and remote outcomes separately.
