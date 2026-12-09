# FakeCall Patcher

Patches APKs to pretend that they can be used as the default phone app. Used to bypass parts of Google's Family Link parental controls software.

Requirements:
- Python
- Java
- [apktool](https://apktool.org/docs/install) (save it as `apktool.jar`)
- `zipalign`
- `apksigner`
- `keytool`, unless you have a development keystore already
- Linux (WSL will probably work as well)

Usage:
- Create a keystore: `keytool -genkeypair -v -keystore fakecall.keystore -alias fakecall -keyalg RSA -keysize 2048 -validity 10000`
- Run `python main.py someapp.apk` to patch `someapp.apk` and generate `app-final.apk`.
