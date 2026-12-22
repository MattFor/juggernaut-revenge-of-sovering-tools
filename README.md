# Juggernaut Revenge of Sovering Tools

[![CI](https://github.com/MattFor/juggernaut-revenge-of-sovering-tools/actions/workflows/ci.yml/badge.svg)](https://github.com/MattFor/juggernaut-revenge-of-sovering-tools/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

Tools to run Juggernaut: Revenge of Sovering on 64-bit-only Android phones through Armbat, including an Android 17 fix.

![The game's own loading picture and a frame of its intro, above the Armbat patch at work: it removes the one method that stops games on Android 17](docs/images/showcase.png)

## Features

- Fix Armbat on Android 17 (API 37). `armbat-android17-patch` removes `GuestContext.getDisplayNoVerify()`, which overrides a newly final method in `ContextWrapper` and triggers `LinkageError` on launch.
- Keep native libraries uncompressed and 16 KB page-aligned when repacking Armbat.
- Verify your own developer-signed v2.4.3 APK and Adreno ATC OBB by SHA-256 and push both into `/sdcard/armbat/` with `juggernaut-install`.
- Run offline. When the matching OBB is present, the game skips Play Licensing and loads local configs directly.
- The repository holds no game files.

## Requirements

- Python 3, Java (`keytool`), `apktool`, Android build-tools (`zipalign`, `apksigner`), and `adb`
- [dima-xd/armbat](https://github.com/dima-xd/armbat) (GPLv3)
- Your own copy of `ru.mail.games.juggernaut` v2.4.3 (`24304`) and its matching `main.24304.ru.mail.games.juggernaut.obb`

## Install

```sh
git clone https://github.com/MattFor/juggernaut-revenge-of-sovering-tools
cd juggernaut-revenge-of-sovering-tools
./install
```

`./install` links `armbat-android17-patch` and `juggernaut-install` into `~/.local/bin`. Keep the clone: the links point into it.

## Usage

```sh
armbat-android17-patch armbat-latest.apk armbat-android17.apk
adb install -r --user 0 armbat-android17.apk
juggernaut-install ru.mail.games.juggernaut-2.4.3.apk main.24304.ru.mail.games.juggernaut.obb
```

Open Armbat on the phone, grant All files access, and tap Juggernaut. [docs/details.md](docs/details.md) explains the engine layout, why Armbat beats a Unity 6 rebuild here, and the Android 17 fix.

## Removal

```sh
./install --remove
```

This removes the links. The signing key stays in `~/.local/share/juggernaut-revenge-of-sovering-tools`.

## License

MIT, see [LICENSE](LICENSE). By [MattFor](https://github.com/MattFor).
