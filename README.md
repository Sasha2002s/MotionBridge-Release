# MotionBridge Downloads

Download the MotionBridge **0.874 public preview** for your phone and computer. Open MotionBridge on both devices and connect them to the same Wi-Fi network. On iPhone or Android, select your computer under **Connection → Nearby computers**. Approve the request only if the six digits match on both devices.

[View releases](https://github.com/Sasha2002s/MotionBridge-Release/releases) · [MotionBridge website](https://sasha2002s.github.io/MotionBridge/)

> **Android** — 0.874 installs over 0.871 and 0.872. Version 0.870 and earlier use a different signing key. Back up your data before uninstalling them. Uninstalling can erase settings and saved pairings.

| Platform | Download |
| --- | --- |
| iOS | [Standard IPA](https://github.com/Sasha2002s/MotionBridge-Release/releases/download/v0.874/MotionBridge-iOS.ipa) · [Pro IPA](https://github.com/Sasha2002s/MotionBridge-Release/releases/download/v0.874/MotionBridge-Pro-iOS.ipa) · [Installation guide](ios-guide/) |
| Android | [Standard APK](https://github.com/Sasha2002s/MotionBridge-Release/releases/download/v0.874/MotionBridge-Android.apk) · [Pro APK](https://github.com/Sasha2002s/MotionBridge-Release/releases/download/v0.874/MotionBridge-Pro-Android.apk) |
| macOS | [Universal ZIP for Apple silicon and Intel](https://github.com/Sasha2002s/MotionBridge-Release/releases/download/v0.874/MotionBridge-macOS-Preview.zip) |
| Windows x64 | [Complete ZIP](https://github.com/Sasha2002s/MotionBridge-Release/releases/download/v0.874/MotionBridge-Windows-x64.zip) · [Standalone EXE for basic control](https://github.com/Sasha2002s/MotionBridge-Release/releases/download/v0.874/MotionBridge-Windows-x64.exe) |

[Download all four platforms](https://github.com/Sasha2002s/MotionBridge-Release/releases/download/v0.874/MotionBridge-Downloads.zip) · [SHA-256 checksums](https://github.com/Sasha2002s/MotionBridge-Release/releases/download/v0.874/SHA256SUMS.txt)

## Use a phone browser without the app

On Windows or Mac, open **Connection → Browser control → Start hosting** and scan the code with your phone. Accept the certificate warning only if the fingerprint matches the one on the computer. Compare the six digits and choose **Allow**. The page works as a touchpad and keyboard. Tap **Camera** or **Microphone** to use them on the computer.

Both devices must be on the same local network. Keep the page open and the phone unlocked. To use the camera and microphone in other apps, install MotionBridge Camera and MotionBridge Microphone on the computer first.

## Clipboard sharing

With 0.871 or later on both devices, you can share text and links between saved computers or with a phone running Pro. Reconnect using a saved pairing. Enable **Clipboard sharing** on both ends under **Connection → Clipboard** on the host computer and **Settings → Clipboard** on the phone. For a computer-to-computer connection, use the viewer’s **Clipboard** panel.

Allow sending only to devices you trust. A device with that permission can request your clipboard. Use **Send clipboard** or **Get clipboard** to transfer text. **Paste remotely** also pastes into the focused computer app.

## iOS

[![Add to AltStore](ios-guide/add-to-altstore.svg)](https://sasha2002s.github.io/MotionBridge/#altstore)

On iPhone or iPad, tap **Add to AltStore** on the linked page and confirm the MotionBridge source in **AltStore Classic**. Choose **MotionBridge Standard** or **MotionBridge Pro**. Both editions require iOS or iPadOS 17.0 or later. Find future updates under **My Apps**.

If the button doesn’t open Classic, copy the [source URL](https://raw.githubusercontent.com/Sasha2002s/MotionBridge-Release/main/altstore.json) into **Sources → +**. See the [installation guide](ios-guide/) for setup and troubleshooting.

**Already installed manually?** Keep the app installed. You may need to install the same edition once from the source with the same Apple Account and signing team. Back up first and stop if asked to delete the app. **Refresh All** renews the signature. Use **Update** for a new version.

### Manual installation

Download `MotionBridge-iOS.ipa` (Standard) or `MotionBridge-Pro-iOS.ipa`. These preview IPAs need to be signed during installation with your own Apple Account. Follow your chosen tool’s setup guide and enable Developer Mode if prompted.

- [AltStore Classic](https://faq.altstore.io/altstore-classic/your-altstore) offers free sideloading via AltServer. Open **My Apps**, tap **+**, and select the IPA. Use **Refresh All** before expiration.
- [SideStore](https://docs.sidestore.io/docs/installation/install) offers free sideloading and on-device refreshing after initial setup. Add the IPA in **My Apps** and follow SideStore’s connection and refresh instructions.
- [Sideloadly](https://sideloadly.io/) installs IPAs from Windows or macOS. Connect your device, select the IPA, sign in with your Apple Account, and start the installation.

**Free Apple Account expiration:** Refresh or reinstall within seven days of signing. If you sign and install on Monday, the installed app expires the following Monday at about the same time. The IPA file itself has no fixed expiration date. [Apple’s provisioning limits](https://developer.apple.com/help/account/basics/about-your-developer-account)

Widget and Live Activity availability depends on the sideloading tool and the capabilities it can sign for your account.

## Android

Open the Standard or Pro APK on your phone. Allow the app you opened it from to install unknown apps if Android prompts you. After installation, you can turn that permission back off. In-place updates require the same edition and signing key.

## macOS

Extract the preview ZIP and move `MotionBridgeMac.app` to **Applications**. This ad hoc signed build is unnotarized. For this preview, follow [Apple’s instructions for opening an app from an unidentified developer](https://support.apple.com/guide/mac-help/open-a-mac-app-from-an-unidentified-developer-mh40616/mac).

## Windows

Extract the complete ZIP and run `MotionBridge.Windows.exe` from the extracted folder. Keep the companion folders alongside it for video encoding, voice effects, and camera support. The standalone EXE is also available for basic control.

## Verify the files

Download the checksum list from the release. From the download folder, run `shasum -a 256 -c SHA256SUMS.txt` on macOS, or use `Get-FileHash .\MotionBridge-Windows-x64.zip -Algorithm SHA256` in Windows PowerShell and compare the result with the ZIP entry. If you downloaded only some files, compare the entries for those files.
