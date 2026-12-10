# Install MotionBridge on iPhone or iPad

[← All downloads](../README.md) · [Get AltStore PAL](https://altstore.io/download)

You can install MotionBridge for free with AltStore Classic and **Remote AltServer**. I plan to keep a free, sideloadable build available even if MotionBridge comes to the App Store or TestFlight.

For this setup, you only need a Mac or Windows PC and a USB cable for the one-time fix in Step 1. After that, continue on your iPhone or iPad.

## 1. Prepare your iPhone or iPad

If AltStore’s temporary download folder (`PublicStaging`) is missing, IPA installation can fail. The script below creates the folder and displays your device’s unique identifier (UDID). You can review the script in a text editor before running it.

Connect your iPhone or iPad to your computer over USB, unlock it, and tap **Trust** if prompted. Download and run the script for your computer.

| Computer | Download | How to run it |
| --- | --- | --- |
| Windows | [Fix-AltStoreWindows.ps1](https://github.com/Sasha2002s/MotionBridge-Release/releases/download/ios-installation-scripts/Fix-AltStoreWindows.ps1) | Right-click the file and choose **Run with PowerShell**. |
| macOS | [Fix-AltStoreMacOS.command](https://github.com/Sasha2002s/MotionBridge-Release/releases/download/ios-installation-scripts/Fix-AltStoreMacOS.command) | Double-click the file. If it lacks execute permissions, run the command below and double-click it again. |

If you saved the macOS script in **Downloads**, open Terminal and run this command.

```sh
chmod +x ~/Downloads/Fix-AltStoreMacOS.command
```

Save the UDID from the script output somewhere private so you can copy it on your iPhone or iPad before signing in. You can unplug the USB cable once the script finishes.

## 2. Set up AltStore Classic with Remote AltServer

1. On your iPhone or iPad, install [AltStore PAL](https://altstore.io/download). Then open the [AltStore Classic download page](https://api.altstore.io/source/marketplace.altstore.io?app=com.rileytestut.AltStore), tap **Add Source**, and install AltStore Classic from AltStore PAL.
2. Follow the video walkthrough to set up **Remote AltServer** in AltStore Classic.
3. Before signing in to your Apple Account in AltStore Classic, copy the UDID you saved in Step 1. Paste it if AltStore asks for it after you sign in.

| Video walkthrough | Download |
| --- | --- |
| Lower resolution | [Download MP4](https://github.com/Sasha2002s/MotionBridge-Release/releases/download/ios-installation-guide/VideoOfSetUpLowRes.mp4) |
| Full resolution | [Download MP4](https://github.com/Sasha2002s/MotionBridge-Release/releases/download/ios-installation-guide/VideoOfSetUpFullRes.mp4) |

## 3. Install MotionBridge

Download one of the IPAs below on your iPhone or iPad and save it to **Files**.

| Edition | Download |
| --- | --- |
| Standard | [MotionBridge-iOS.ipa](https://github.com/Sasha2002s/MotionBridge-Release/releases/download/v0.865/MotionBridge-iOS.ipa) |
| Pro | [MotionBridge-Pro-iOS.ipa](https://github.com/Sasha2002s/MotionBridge-Release/releases/download/v0.865/MotionBridge-Pro-iOS.ipa) |

With Wi-Fi and **LocalDevVPN** connected, open **AltStore Classic → My Apps**, tap **+**, and select the downloaded IPA.

With a free Apple Account, refresh MotionBridge within seven days of signing. Open **AltStore Classic → My Apps → Refresh All** while connected to Wi-Fi and LocalDevVPN.
