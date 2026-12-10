# Install MotionBridge on iPhone or iPad

[← All downloads](../README.md) · [Get AltStore Classic](https://altstore.io/)

You can install the MotionBridge preview for free using AltStore Classic. I plan to keep a free, sideloadable build available even if MotionBridge comes to the App Store or TestFlight.

For setup, you’ll need a Mac or Windows PC, a USB cable, and an Apple Account. A free Apple Account works.

## 1. Prepare your iPhone or iPad

Connect your device to your computer over USB, unlock it, and tap **Trust** if prompted.

If AltStore gets stuck while downloading or installing the IPA because the device is missing the `PublicStaging` folder, run the script for your computer and try again. The script creates the temporary folder on your device and prints its unique device identifier (UDID). You can open the script in a text editor to review it before running it.

| Computer | Download | How to run it |
| --- | --- | --- |
| Windows | [Fix-AltStoreWindows.ps1](https://github.com/Sasha2002s/MotionBridge-Release/releases/download/ios-installation-scripts/Fix-AltStoreWindows.ps1) | Right-click the downloaded file and choose **Run with PowerShell**. |
| macOS | [Fix-AltStoreMacOS.command](https://github.com/Sasha2002s/MotionBridge-Release/releases/download/ios-installation-scripts/Fix-AltStoreMacOS.command) | Double-click the downloaded file to open it in Terminal. If macOS says it lacks execute permissions, use the command below and then double-click it again. |

If you saved the macOS script in **Downloads**, open Terminal and run:

```sh
chmod +x ~/Downloads/Fix-AltStoreMacOS.command
```

If your setup asks for the device’s UDID, copy it from the script output before signing in so you can paste it when prompted. Keep it private.

## 2. Install AltStore Classic

Download AltServer for your computer and follow the official setup instructions for [macOS](https://faq.altstore.io/altstore-classic/how-to-install-altstore-macos) or [Windows](https://faq.altstore.io/altstore-classic/how-to-install-altstore-windows).

With your device connected, open the AltServer menu in the Mac menu bar or Windows system tray. Choose **Install AltStore**, select your device, and follow the Apple Account sign-in prompts. If iOS asks you to trust the developer, open **Settings → General → VPN & Device Management** and select your Apple Account. If prompted, enable **Developer Mode** under **Settings → Privacy & Security** and follow the restart instructions.

Download the recorded setup walkthrough in [lower resolution](https://github.com/Sasha2002s/MotionBridge-Release/releases/download/ios-installation-guide/VideoOfSetUpLowRes.mp4) or [full resolution](https://github.com/Sasha2002s/MotionBridge-Release/releases/download/ios-installation-guide/VideoOfSetUpFullRes.mp4).

## 3. Download and install MotionBridge

On your iPhone or iPad, choose an edition and save the IPA to **Files**.

| Edition | Download |
| --- | --- |
| Standard | [MotionBridge-iOS.ipa](https://github.com/Sasha2002s/MotionBridge-Release/releases/download/v0.865/MotionBridge-iOS.ipa) |
| Pro | [MotionBridge-Pro-iOS.ipa](https://github.com/Sasha2002s/MotionBridge-Release/releases/download/v0.865/MotionBridge-Pro-iOS.ipa) |

Keep AltServer running and your device connected. In AltStore, open **My Apps**, tap **+**, and select the downloaded IPA. Wait for MotionBridge to appear on your Home Screen.

## 4. Pair with your computer

Run the [Mac or Windows companion app](../README.md) and connect both devices to the same Wi-Fi network. In MotionBridge on your iPhone or iPad, open **Connection → Nearby computers** and select your computer. Check that the six-digit code matches on both devices, then choose **Allow** on the computer.

## Keep MotionBridge working

With a free Apple Account, app signing expires after **seven days**. Before it expires, open **AltStore → My Apps → Refresh All** to renew AltStore and MotionBridge. Keep [AltServer](https://faq.altstore.io/altstore-classic/altserver) running and connect your device by USB or use the same Wi-Fi network with Wi-Fi sync enabled.
