<div align="left">

# Reviving the Sony Xperia M2 Dual

**From Sony's Android 5.1.1 to LineageOS 15.1 (Android 8.1) with Google Play — every step, file, checksum and original source in one place.**

![LineageOS](https://img.shields.io/badge/LineageOS_15.1-fed001?style=for-the-badge&logo=lineageos&logoColor=1a1a00)
![Android](https://img.shields.io/badge/Android_8.1-2d2d2d?style=for-the-badge&logo=android&logoColor=fed001)
![Sony](https://img.shields.io/badge/Xperia_D2302-fed001?style=for-the-badge&logo=sony&logoColor=1a1a00)
![Linux](https://img.shields.io/badge/Linux-2d2d2d?style=for-the-badge&logo=linux&logoColor=fed001)
![License](https://img.shields.io/badge/GPL--3.0-fed001?style=for-the-badge&logo=gnu&logoColor=1a1a00)

**[Open the website](https://muhammadzaini213.github.io/Reviving-Sony-Xperia-Dual/)**

</div>

## Preview

<p align="center">
  <img src="docs/images/cover.png" width="64%" alt="The phone on Android 5.1.1 and on Android 8.1.0" />
  <img src="docs/images/about.png" width="29%" alt="About phone page showing LineageOS 15.1" />
</p>

> The same phone before and after, and the About phone page once LineageOS is installed.

> **Read this first.** The installation erases the phone and can make it unusable. It was carried out on one D2302 with an unlocked bootloader and firmware 18.6.A.0.182. No warranty.

## Features

- **Illustrated guide:** [26-page PDF](docs/Xperia-M2-Dual-LineageOS-Guide.pdf) — preparation, backup, installation, first start and troubleshooting.
- **Exact files:** SHA-256 for every file — copies from another mirror can be compared with the ones used here.
- **Kept copies:** TWRP and Magisk are attached to the [release](https://github.com/muhammadzaini213/Reviving-Sony-Xperia-Dual/releases) — the official TWRP pages for this phone are already gone.
- **Boot image converter:** `elf2boot.py` — repacks Sony's ELF boot image so Magisk can patch it.
- **KitKat route:** how to reach 5.1.1 first — *unverified*, collected from linked sources.

## Requirements

| Item | Needed | Notes |
|---|---|---|
| Phone | Xperia M2 D2302, D2303, D2305, D2306, D2403 or D2406 | Accepted by the installer; only D2302 was tested |
| Firmware | Sony 18.6.A.0.182 (Android 5.1.1) | The modem software is reused |
| Bootloader | Unlocked | [Sony's instructions](https://opendevices.sony.net/aosp-on-xperia-open-devices/get-started/unlock-bootloader/how-to-unlock-bootloader) |
| Computer | Linux with `adb` and `fastboot` | About 4 GB of free space |

## Installation

Short form. Read the [guide](docs/Xperia-M2-Dual-LineageOS-Guide.pdf) before running any of it.

```bash
# 1. Check the downloaded files against the table below
sha256sum *.zip *.img

# 2. Start TWRP from memory, nothing is written to the phone
adb reboot bootloader
fastboot boot twrp-3.2.1-0-eagle.img

# 3. Back up the partitions — see chapter 5 of the guide

# 4. Erase the old system
for p in system data cache dalvik; do adb shell twrp wipe $p; done

# 5. Copy and install LineageOS, then Open GApps
adb shell mkdir -p /sdcard/rom
adb push lineage-15.1-20220311-UNOFFICIAL-eagle.zip /sdcard/rom/
adb push open_gapps-arm-8.1-pico-20220215.zip /sdcard/rom/
adb shell twrp install /sdcard/rom/lineage-15.1-20220311-UNOFFICIAL-eagle.zip
adb shell twrp install /sdcard/rom/open_gapps-arm-8.1-pico-20220215.zip

# 6. Restart; if a battery picture appears, unplug the cable and hold the power key
adb reboot
```

## Files and sources

| File | Where to get it | SHA-256 |
|---|---|---|
| `lineage-15.1-20220311-UNOFFICIAL-eagle.zip` | [f2065.ru](https://f2065.ru/en/android/android_m2_en/) — reference only | `8c0c222956a3324555d27408ca82175951bf2f4ac2bde5ef6d14f8a14bbc41d7` |
| `open_gapps-arm-8.1-pico-20220215.zip` | [SourceForge](https://sourceforge.net/projects/opengapps/files/arm/20220215/) — reference only | `034c91278ab3c7f9af15fb8a77633dabaf490105cc42ad7d5be616220202f2d4` |
| `twrp-3.2.1-0-eagle.img` | [Release](https://github.com/muhammadzaini213/Reviving-Sony-Xperia-Dual/releases) or [AndroidFileHost](https://www.androidfilehost.com/?w=files&flid=280123) | `84bc561f6fee96b40e7032c4767212f83ec47058db6d4287d206aaa2432e8f1d` |
| `TWRP-eagle-20210118.rar` | [Release](https://github.com/muhammadzaini213/Reviving-Sony-Xperia-Dual/releases) or [f2065.ru](https://f2065.ru/en/android/android_m2_en/) | `7d81ef9e7144da734104595d5a6d691140a23b78c0c72f2e0f343e2e93bbd20a` |
| `Magisk-v25.2.apk` | [Release](https://github.com/muhammadzaini213/Reviving-Sony-Xperia-Dual/releases) or [GitHub](https://github.com/topjohnwu/Magisk/releases/tag/v25.2) | `0bdc32918b6ea502dca769b1c7089200da51ea1def170824c2812925b426d509` |

> Open GApps forbids public mirrors. The LineageOS build contains Sony and Qualcomm components and states no terms for mirrors. Both are listed as references only.

> `flashtool.net` now shows a gambling site. Do not download Flashtool from it — the source code is at [Androxyde/Flashtool](https://github.com/Androxyde/Flashtool).

## Known limits

| Area | State |
|---|---|
| Security updates | End at 5 October 2021 — not suitable for banking |
| WhatsApp | Refused to register a number on this phone, cause unknown |
| Calls, SMS, mobile data | Not tested, no SIM card was inserted |
| Charging while switched off | Faulty, listed by the author of the build |
| Restoring the backup | Not tested |

## Project structure

```
Reviving-Sony-Xperia-Dual/
├── docs/
│   ├── Xperia-M2-Dual-LineageOS-Guide.pdf   # The full guide
│   ├── index.html                           # The website
│   ├── icon.png                             # Website icon
│   └── images/                              # Pictures for both pages
├── tools/
│   └── elf2boot.py                          # Sony ELF boot image -> Android boot image
├── LICENSE                                  # GPL-3.0
└── README.md
```

## Credits

| Work | Author | Source code |
|---|---|---|
| LineageOS 15.1 for eagle, TWRP 3.5.0 | [f2065](https://f2065.ru/en/android/android_m2_en/) | [device-sony-eagle](https://github.com/f2065/device-sony-eagle), [android_kernel_sony_msm8226](https://github.com/f2065/android_kernel_sony_msm8226), [platform_manifest_twrp_lineageos](https://github.com/f2065/platform_manifest_twrp_lineageos), [build_android](https://github.com/f2065/build_android) |
| TWRP 3.2.1 for eagle | [sgspluss](https://xdaforums.com/t/recovery-eagle-team-win-recovery-project.3807714/) | [github.com/sgspluss](https://github.com/sgspluss), as named by the author |
| TWRP | TeamWin | [android_bootable_recovery](https://github.com/TeamWin/android_bootable_recovery) |
| Magisk | topjohnwu | [Magisk v25.2](https://github.com/topjohnwu/Magisk/tree/v25.2) |

## License

The guide and `elf2boot.py` are released under [GPL-3.0](LICENSE). The files attached to the release keep the licenses of their own projects.

## Privacy

Never publish a copy of your `TA` partition or a picture of the service menu's Configuration page — they identify your phone.

## Connect

[![GitHub](https://img.shields.io/badge/GitHub-Muhammad%20Zaini-fed001?style=for-the-badge&logo=github&logoColor=1a1a00)](https://github.com/muhammadzaini213)
