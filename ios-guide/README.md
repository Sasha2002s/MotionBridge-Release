# Install MotionBridge on iPhone or iPad

[← All downloads](../README.md) · [Get AltStore PAL](https://altstore.io/download)

[![Add to AltStore](add-to-altstore.svg)](https://sasha2002s.github.io/MotionBridge/#altstore)

MotionBridge Standard and Pro require iOS or iPadOS 17.0 or later. These IPAs use **AltStore Classic**. If Classic is already set up, [add the source](#add-the-motionbridge-source) or [install an IPA manually](#manual-ipa-installation).

For a computer-based setup, follow the [AltStore Classic instructions](https://faq.altstore.io/altstore-classic/how-to-install-altstore-windows) on Windows or [use AltServer on macOS](https://faq.altstore.io/altstore-classic/how-to-install-altstore-macos). Connect to your AltServer when installing, updating or refreshing apps. Enable Developer Mode if prompted.

## Add the MotionBridge source

1. Open [MotionBridge in Safari](https://sasha2002s.github.io/MotionBridge/#altstore) on your device. Tap **Add to AltStore**, then confirm the source in Classic.
2. If the link doesn’t launch Classic, open **Sources → +** and paste the URL below.
3. Open the source, choose **MotionBridge Standard** or **MotionBridge Pro** and install. Use **My Apps → Update** for future compatible releases.

```text
https://raw.githubusercontent.com/Sasha2002s/MotionBridge-Release/main/altstore.json
```

### Moving from a manual install

Back up first. Keep the existing app installed and use the same Apple Account, signing team and edition. If Classic does not associate the existing install automatically, you may need to install that edition once from the source over your existing copy. If Classic only offers **Open**, check again when a newer version is available. If prompted to delete the app, stop. A switch of team or edition can change access to saved data. Data retention during this transition still needs device verification.

### Signing and refresh

An **Update** installs a new build. **Refresh All** renews the signature of your installed apps. With a free Apple Account, refresh before the seven-day expiry. The source does not extend that period or bypass app and App ID limits. The Pro widget is an extension and may need a separate App ID. Its availability depends on the signing setup.

## Optional Remote AltServer setup

See [Remote AltServers](https://faq.altstore.io/altstore-classic/remote-altservers) and follow Classic’s setup prompts. Remote installation and refresh require **Wi-Fi and LocalDevVPN**. Cellular service alone is insufficient. If a server is unavailable, wait or select another in Classic’s settings. A local AltServer on a Mac or PC remains an alternative.

If you already have Classic, skip the PAL download. Where AltStore PAL is available, it can install Classic. Add the MotionBridge source inside Classic.

### Set up AltStore Classic with Remote AltServer

1. If using the PAL route, install [AltStore PAL](https://altstore.io/download). Then open the [AltStore Classic download page](https://api.altstore.io/source/marketplace.altstore.io?app=com.rileytestut.AltStore), tap **Add Source**, and install AltStore Classic from AltStore PAL.
2. Follow the video walkthrough to set up **Remote AltServer** in AltStore Classic.
3. After setup, [add the MotionBridge source](#add-the-motionbridge-source).

Older instructions showed how to create a temporary folder for IPA downloads. Skip that step in older walkthroughs.

| Video walkthrough | Download |
| --- | --- |
| Lower resolution | [Download MP4](https://github.com/Sasha2002s/MotionBridge-Release/releases/download/ios-installation-guide/VideoOfSetUpLowRes.mp4) |
| Full resolution | [Download MP4](https://github.com/Sasha2002s/MotionBridge-Release/releases/download/ios-installation-guide/VideoOfSetUpFullRes.mp4) |

## Manual IPA installation

If you prefer manual installation, download one of the 0.880 IPAs below on your iPhone or iPad and save it to **Files**.

| Edition | Download |
| --- | --- |
| Standard | [MotionBridge-iOS.ipa](https://github.com/Sasha2002s/MotionBridge-Release/releases/download/v0.880/MotionBridge-iOS.ipa) |
| Pro | [MotionBridge-Pro-iOS.ipa](https://github.com/Sasha2002s/MotionBridge-Release/releases/download/v0.880/MotionBridge-Pro-iOS.ipa) |

Connect to your local AltServer or use Wi-Fi and LocalDevVPN for Remote AltServer. Open **AltStore Classic → My Apps**, tap **+**, and select the downloaded IPA. Continue refreshing before expiry.

[Real-device migration test plan](../ALTSTORE.md#real-device-migration-test)
