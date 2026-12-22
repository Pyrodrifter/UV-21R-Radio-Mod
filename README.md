# UV-21R Radio Mod

Custom firmware and apps for the **Baofeng UV-21R** (NRF board), made for its upright 128x160 screen and all
its keys, including the centre OK key and the third side key.

![Home screens, modes, scan, SETTINGS, TEXT, CHAN MGR, SEARCH/QT SCAN, FM, RADIO WATCH, ARCADE and PUZZLES](docs/screenshots/screens.png)

It is ported from the [AR-5RM Radio Mod](https://github.com/Pyrodrifter/AR-5RM-Radio-Mod), a fork of the
[UV-5RM Radio Mod](https://github.com/jakegarrett13-afk/UV-5RM-Radio-Mod) by jakegarrett13-afk, which is built on
[bf-5rh-firmware-open](https://github.com/sophiel-meow/bf-5rh-firmware-open).

> **There is no way back to the factory firmware.** No copy of it has been published. The radio's bootloader is
> not touched, so a bad flash can be followed by another one, but only with custom firmware. This has been
> tested on **one radio**. Use it at your own risk.

## Check your radio first

"UV-21R" is sold with different boards inside, and this fits only one of them.

| | This firmware's board |
|---|---|
| Version shown by the factory firmware | `UV21NRF` (tested on `v0.07`) |
| Main board marking | `BF_UV21_HD_V1.1` |
| RF chip | FD6818 |

If yours says anything else, **don't flash it**. The "UV-21R V2" with an RDA1846 chip is a different radio.

## What works

Checked on the radio: FM, VHF and UHF receive, airband AM, FM broadcast, transmit with voice on VHF and UHF, every key,
the light, the red and green LEDs, switching off, and saving settings and channels.

| App | What it does |
|---|---|
| **SETTINGS** | Radio, audio, display, key and system menus |
| **TEXT** | Messages of up to 50 characters between radios, with delivery check |
| **CHAN MGR** | Edit, move and sort channels on the radio |
| **SEARCH/QT SCAN** | Find a nearby signal's frequency, or a channel's tone |
| **RADIO WATCH** | Scan named lists of channels ([needs lists](#lists-and-passes)) |
| **SATELLITE RX** | Follow an FM satellite downlink, with Doppler correction ([needs passes](#lists-and-passes)) |
| **ARCADE** | Snake II, Space Impact and Rapid Roll |
| **PUZZLES** | Blocks, Minesweeper and 2048 |
| **FM** | Broadcast FM with presets and auto-scan |

**Not measured or not tested yet:**

- **Transmit power.** Low, Mid and High use the radio's own factory calibration and Baofeng's drive settings,
  but nobody has put a power meter on it. Only Low has been listened to.
- **The low-battery limit.** Below about 6.0 V the radio shows `TX PROHIBITED` instead of transmitting, by the
  same rule as Baofeng's UV-K6 firmware. It hasn't been tried with a flat battery.
- **TEXT, RADIO WATCH and SATELLITE RX on the air.**

The four color themes:

![The home screen in four themes](docs/screenshots/themes.png)

## Keys

| Key | What it does |
|---|---|
| **OK** (centre) | The same as MENU |
| **VFO/MR** | Switches between frequency and channel mode |
| **A/B** | Switches between the two sides |
| **Top side key** | Your choice in `SETTINGS` → `KEYS` |
| **Middle side key** | Mode menu (BAND) |
| **Bottom side key** | A/B. **Hold** for VFO/MR, also inside apps |

Hold PTT for a moment. A press shorter than 0.04 s is ignored, because the PTT line is shared with the cable
and the headset jack.

## Install

You need a Baofeng programming cable, [Python](https://www.python.org/downloads/), and pyserial
(`python -m pip install pyserial`). Run everything from this folder, and change `COM7` to your port.

**1. Back up the radio** while it still runs the factory firmware. Turn it on normally. This only reads:

```
python tools/radio_read.py COM7 backup/factory_memory.img
```

**2. Enter flash mode.** Take the battery out for 10 seconds and put it back. Hold **both side keys below PTT** and
turn the radio on. The screen stays dark and the light comes on. Check that it answers (this writes nothing):

```
python tools/bootloader_probe.py COM7
```

**3. Flash the firmware:**

```
python tools/flash_bf.py firmware/UV-21R_NRF_v1.0.2.BF COM7 e91726c85b839ce5
```

**4. Install the apps.** Wait for the home screen, then:

```
python tools/install_apps.py COM7 apps backup/slots
```

To update later, repeat steps 2 to 4 with a new backup folder name in step 4. Your channels, settings, messages
and scores stay.

**5. Unplug the cable before you transmit**, and always have an antenna or a dummy load fitted.

## The CPS

CHIRP no longer works with the radio after flashing. Use [UV-21R_CPS.html](UV-21R_CPS.html) instead: one file that
edits channels, radio settings, side keys, the startup picture and tone, and themes, and installs the nine apps.

![The CPS with the nine apps chosen](docs/screenshots/cps.png)

1. Download it from the [latest release](https://github.com/Pyrodrifter/UV-21R-Radio-Mod/releases/latest) and open it
   in Chrome or Edge. It works offline, and is set to **UV-21R NRF** when it opens.
2. Turn the radio on, plug in the cable, choose **Read radio** and pick the cable's port.
3. Make your changes and write them. It saves a backup of the radio first.

> **It hasn't been tried on a real UV-21R yet**, only against a simulated radio. Make a backup first:
> `python tools/backup_radio.py COM7 backup/radio`. To flash firmware, use the steps above.

You can also edit channels on the radio itself with CHAN MGR.

It is the [AR-5RM Radio Mod CPS](https://github.com/Pyrodrifter/AR-5RM-Radio-Mod#the-cps) with this radio's apps and
firmware in it. [cps/build_cps.py](cps/build_cps.py) makes it from that page.

### Lists and passes

RADIO WATCH's lists and SATELLITE RX's passes come from the CPS, and it doesn't have those two pages for the
UV-21R yet. Until it does, both apps open but have nothing to work with.

**Never install apps made for the UV-5RM or AR-5RM.** They are laid out for another screen, and some drive the RF
chip on pins that are keypad lines here.

## Transmit limits

- **Bands:** 136-174, 220-260 and 400-520 MHz. `SETTINGS` → `SYSTEM` → `FLOCK` can limit it further.
- **`TXINH`** in SETTINGS blocks transmitting altogether.

You are responsible for what you transmit. Most of these frequencies need a licence.

## Building from source

Needs [Rust](https://rustup.rs) 1.99.1 with the `thumbv7em-none-eabi` target:

```
sh tools/build.sh C:/t/uv21 C:/t/uv21/out PATH_TO_FACTORY_IMAGES
```

`firmware-source` is the AR-5RM firmware with a `uv21r-nrf` feature. Its AR-5RM and UV-5RM builds are still byte for
byte the same as before the port. The last argument is a folder of Baofeng `.BF` files, such as the ones in
[Baofeng-UV-5RM-5RH-RE](https://github.com/amoxu/Baofeng-UV-5RM-5RH-RE/tree/main/factory_firmware), which the packer
checks itself against. The firmware builds to the same bytes from any folder. Some apps don't, because the folder's
path changes the order of their code.

- [Screen emulator](tools/emulator/README.md): run the screens and apps on a PC.
- [Hardware notes](docs/HARDWARE.md): the pin map and how it was found.

## Credits and license

- **Firmware base:** [bf-5rh-firmware-open](https://github.com/sophiel-meow/bf-5rh-firmware-open) and
  [bf-k61-firmware-aura](https://github.com/sophiel-meow/bf-k61-firmware-aura) by sophiel-meow
- **UV-5RM Radio Mod**, its apps, and the [UV-25 Radio Mod](https://github.com/jakegarrett13-afk/UV-25-Radio-Mod)'s
  FD6818 filter, AM and PTT settings: jakegarrett13-afk
- **Wiring reference:** a public copy of the
  [UV-K6 vendor source](https://github.com/cnt7/BAOFENG-UV-K6-Firmware)
- **License:** GPL-3.0, the same as the firmware it's built on. See [LICENSE](LICENSE)

Provided as is, with no warranty. Not affiliated with Baofeng.
