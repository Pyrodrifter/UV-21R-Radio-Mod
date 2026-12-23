<div align="center">

# UV-21R Radio Mod

**Custom firmware, nine apps and a PC editor for the Baofeng UV-21R (NRF board)**

[![Latest release](https://img.shields.io/github/v/release/Pyrodrifter/UV-21R-Radio-Mod?label=release&color=ffb020)](https://github.com/Pyrodrifter/UV-21R-Radio-Mod/releases/latest)
[![Board: BF_UV21_HD_V1.1](https://img.shields.io/badge/board-BF__UV21__HD__V1.1-4a5058)](#check-your-radio-first)
[![License: GPL-3.0](https://img.shields.io/badge/license-GPL--3.0-4a5058)](LICENSE)

<img src="docs/screenshots/hero.png" alt="Five radio screens: dual watch, a single channel receiving, FM radio, Blocks and 2048">

<br>

[**Download**](https://github.com/Pyrodrifter/UV-21R-Radio-Mod/releases/latest) · [Check your radio](#check-your-radio-first) · [Apps](#apps) · [Keys](#keys) · [Install](#install) · [CPS](#the-cps) · [Transmit limits](#transmit-limits) · [Build](#building-from-source)

</div>

- **Made for this radio:** every screen is laid out for the upright 128x160 display, and all its keys work,
  including the centre OK key and the third side key.
- **Names you can read:** the channel name is the biggest thing on the home screen.
- **Nine apps** in slots you can fill as you like, from channel editing to Snake.
- **Edit it on your PC:** one offline page handles channels, settings, themes, the startup picture and startup animations.

> [!WARNING]
> **There is no way back to the factory firmware.** No copy of it has been published. The radio's bootloader is not
> touched, so a bad flash can be followed by another one, but only with custom firmware. This has been tested on
> **one radio**. Use it at your own risk.

## Check your radio first

"UV-21R" is sold with different boards inside, and this fits only one of them.

| What to check | This firmware's board |
|---|---|
| Version shown by the factory firmware | `UV21NRF` (tested on `v0.07`) |
| Main board marking | `BF_UV21_HD_V1.1` |
| RF chip | FD6818 |

If yours says anything else, **don't flash it**. The "UV-21R V2" with an RDA1846 chip is a different radio.

## On the radio

<div align="center">
<img src="docs/screenshots/home.png" width="800" alt="Transmitting, the mode menu, scanning, and typing a frequency">
<br><sub>Transmitting, the mode menu, scanning, and typing a frequency</sub>
</div>

### UIs

<div align="center">
<img src="docs/screenshots/ui/colors.png" width="800" alt="The Current, Clean, Rounded, Original, Yetifeng and Kestrel home screens in five themes">
</div>

**Apps & firmware** in the CPS has six UIs to flash: Current, Clean, Rounded, Original, Yetifeng and Kestrel, from left
to right above. Current, Clean and Rounded are this project's. The others were redrawn for the UV-21R from other projects:

- **Original**, by [jakegarrett13-afk](https://github.com/jakegarrett13-afk/UV-5RM-Radio-Mod)
- **Yetifeng**, by [bryceroyal](https://github.com/bryceroyal/Yetifeng5RM) (GPL-3.0)
- **Kestrel**, by [polystirenman](https://github.com/polystirenman/UV-5RM-Kestrel) (GPL-3.0)

They are the same firmware apart from the screens, and every theme works on all of them. All six have three key
functions that v1.0.3 doesn't: the centre key opens the mode menu, hold **7** is dual watch and hold **9** is screen brightness. Features that only exist in the other projects' own firmware are not included. **Never flash those projects' own files on a UV-21R.** All six run on a real UV-21R.

### Themes

<div align="center">
<img src="docs/screenshots/themes.png" width="800" alt="The dual watch home screen in the Night Ops, Recon, Naval and Light themes">
<br><sub>Night Ops, Recon, Naval and Light</sub>
</div>

## Apps

<table>
<tr>
<td align="center" valign="top" width="33%"><img src="docs/screenshots/apps/settings.png" width="150" alt="The SETTINGS app"><br><b>SETTINGS</b><br>Radio, audio, display, key and system menus</td>
<td align="center" valign="top" width="33%"><img src="docs/screenshots/apps/chan-mgr.png" width="150" alt="The CHAN MGR app"><br><b>CHAN MGR</b><br>Edit, move and sort channels on the radio</td>
<td align="center" valign="top" width="33%"><img src="docs/screenshots/apps/search-qt-scan.png" width="150" alt="The SEARCH/QT SCAN app"><br><b>SEARCH/QT SCAN</b><br>Find a nearby signal's frequency, or a channel's tone</td>
</tr>
<tr>
<td align="center" valign="top" width="33%"><img src="docs/screenshots/apps/fm.png" width="150" alt="The FM app"><br><b>FM</b><br>Broadcast FM with presets and auto-scan</td>
<td align="center" valign="top" width="33%"><img src="docs/screenshots/apps/text.png" width="150" alt="The TEXT app"><br><b>TEXT</b><br>Messages of up to 50 characters between radios, with delivery check</td>
<td align="center" valign="top" width="33%"><img src="docs/screenshots/apps/radio-watch.png" width="150" alt="The RADIO WATCH app"><br><b>RADIO WATCH</b><br>Scan named lists of channels (<a href="#lists-and-passes">needs lists</a>)</td>
</tr>
<tr>
<td align="center" valign="top" width="33%"><img src="docs/screenshots/apps/satellite-rx.png" width="150" alt="The SATELLITE RX app"><br><b>SATELLITE RX</b><br>Follow an FM satellite downlink, with Doppler correction (<a href="#lists-and-passes">needs passes</a>)</td>
<td align="center" valign="top" width="33%"><img src="docs/screenshots/apps/arcade.png" width="150" alt="The ARCADE app"><br><b>ARCADE</b><br>Snake II, Space Impact and Rapid Roll</td>
<td align="center" valign="top" width="33%"><img src="docs/screenshots/apps/puzzles.png" width="150" alt="The PUZZLES app"><br><b>PUZZLES</b><br>Blocks, Minesweeper and 2048</td>
</tr>
</table>

<div align="center">
<br>
<img src="docs/screenshots/games.png" width="800" alt="Snake II, Space Impact, Rapid Roll, Blocks, Minesweeper and 2048 being played">
<br><sub>Snake II, Space Impact, Rapid Roll, Blocks, Minesweeper and 2048</sub>
</div>

> [!CAUTION]
> **Never install apps made for the UV-5RM or AR-5RM.** They are laid out for another screen, and some drive the RF
> chip on pins that are keypad lines here.

## What has been tested

| Status | What |
|---|---|
| **Checked on the radio** | FM, VHF and UHF receive, airband AM, FM broadcast, transmit with voice on VHF and UHF, every key, the light, the red and green LEDs, switching off, and saving settings and channels |
| **Checked on the radio** | The CPS: reading and writing channels, settings, themes, the startup picture, a startup animation and an app, each read back and compared, and flashing the firmware |
| **Checked on the radio** | All six UIs, each flashed in turn: the screens, the centre key and the hold keys work, and channels, settings and apps read back intact |
| **With PTT, into a dummy load** | The airband block, in v1.0.3: the radio refuses to transmit on 136-137 and 225-260 MHz, and an SDR saw nothing there. The check in the finished firmware was also run on 480,000 frequencies from 0 to 1,200 MHz |
| **Not measured** | **Transmit power.** Low, Mid and High use the radio's own factory calibration and Baofeng's drive settings, but nobody has put a power meter on it. Only Low has been listened to |
| **Not tested** | **The low-battery limit.** Below about 6.0 V the radio shows `TX PROHIBITED` instead of transmitting, by the same rule as Baofeng's UV-K6 firmware. It hasn't been tried with a flat battery |
| **Not tested** | TEXT, RADIO WATCH and SATELLITE RX on the air |

## Keys

| Key | What it does |
|---|---|
| **OK** (centre) | Opens the mode menu, to choose a band or service. In menus and apps, and while you type a channel, it's OK, the same as MENU. In v1.0.3 it's always the same as MENU. |
| **VFO/MR** | Switches between frequency and channel mode |
| **A/B** | Switches between the two sides |
| Hold **7** | Turn dual watch on or off (the UI files, not v1.0.3) |
| Hold **8** | Change the power level: Low, Mid or High |
| Hold **9** | Change the screen brightness: full, half, quarter, then an eighth. The radio remembers it (the UI files, not v1.0.3). |
| **Top side key** | Your choice in `SETTINGS` → `KEYS` |
| **Middle side key** | Mode menu (BAND) |
| **Bottom side key** | A/B. **Hold** for VFO/MR, also inside apps |

> [!TIP]
> Hold PTT for a moment. A press shorter than 0.04 s is ignored, because the PTT line is shared with the cable and the
> headset jack.

## Install

You need:

- a Baofeng programming cable
- [Python](https://www.python.org/downloads/) with pyserial: `python -m pip install pyserial`
- this project: **Code** → **Download ZIP** above, then unpack it

Run everything from the unpacked folder, and change `COM7` to your port.

### 1. Back up the radio

Do this while it still runs the factory firmware. Turn it on normally. This only reads:

```
python tools/radio_read.py COM7 backup/factory_memory.img
```

### 2. Enter flash mode

Take the battery out for 10 seconds and put it back. Hold **both side keys below PTT** and
turn the radio on. The screen stays dark and the light comes on. Check that it answers (this writes nothing):

```
python tools/bootloader_probe.py COM7
```

### 3. Flash the firmware

```
python tools/flash_bf.py firmware/UV-21R_NRF_v1.0.3.BF COM7 0fda0d6da593f7ae
```

### 4. Install the apps

Wait for the home screen, then:

```
python tools/install_apps.py COM7 apps backup/slots
```

To update later, repeat steps 2 to 4 with a new backup folder name in step 4. Your channels, settings, messages
and scores stay.

> [!IMPORTANT]
> **Unplug the cable before you transmit**, and always have an antenna or a dummy load fitted.

## The CPS

CHIRP no longer works with the radio after flashing. **[UV-21R_CPS.html](UV-21R_CPS.html)** takes its place: one file
that edits channels, radio settings, side keys, the startup picture and tone, and themes, and installs the nine apps.

![The CPS with the nine apps chosen](docs/screenshots/cps.png)

1. Download it from the [latest release](https://github.com/Pyrodrifter/UV-21R-Radio-Mod/releases/latest) and open it in Chrome or Edge. It works offline, and is
   set to **UV-21R NRF** when it opens.
2. Turn the radio on, plug in the cable, choose **Read radio** and pick the cable's port.
3. Make your changes and write them. It saves a backup of the radio first.

> [!NOTE]
> Reading, writing and flashing firmware have been tested on a real UV-21R. For the first install, back up the factory
> firmware with the [install steps](#install) first: the CPS can't do that.

You can also edit channels on the radio itself with CHAN MGR.

### Startup pictures and animations

Twenty-two pictures made for the UV-21R's screen are built in. Open **Appearance**, choose **Read appearance**, pick one
and choose **Write and verify**. You can also use a picture of your own.

![Startup pictures: Sunset tower, Carrier, Radar, Night pass, Beacon, City lights, Aurora, Ground station, Terminal and Operator](docs/screenshots/pictures.png)

![3D startup pictures: Handheld, Sky island, Vacuum tubes, Dish array, Rover, Table radio, Meadow and Aquarium](docs/screenshots/pictures-3d.png)

![More 3D startup pictures: Eco city, Arcade cabinet, Submarine and Lava lamps](docs/screenshots/pictures-3d-2.png)

The radio can also play an animation when it starts, in place of the picture. Open **Startup animation**, pick one
and choose **Write to radio**, or make your own from a GIF, pictures or a short video. **Remove from radio** brings
the picture back. Pressing the power key skips it.

Each one has a startup tone made for it, and the animations' tones follow what happens on the screen. Tick **With its
startup tone** before you pick, or find them in the list on the **Startup tone** page. Tones are written from there, or
together with a picture.

![Startup animations: Liftoff, Campfire, Visitors and Lighthouse](docs/screenshots/animations.gif)

![3D startup animations: Blocks, Night drive, Orbit, Power on, Strike and Aero](docs/screenshots/animations-3d.gif)

![More 3D startup animations: Turkey, Pipes, Dolphin and Warp](docs/screenshots/animations-3d-2.gif)

![Modern and arty startup animations: Silk, Liquid, Ripple, Letters, Mobile, Tiles, Crane, One line, Hologram, Ink and Kaleidoscope](docs/screenshots/animations-3d-3.gif)

![Art startup animations: Paper sea, Starry, Boogie, Op art, Cut outs, Koi, Threads, Bloom and Stairs](docs/screenshots/animations-3d-4.gif)

![Art startup animations: Fuji, Pop art, Zen, Jellyfish, Golden tree, Deco, Circles, Lanterns, Whale and Soft clock](docs/screenshots/animations-3d-5.gif)

### Lists and passes

RADIO WATCH's lists and SATELLITE RX's passes come from the CPS, and it doesn't have those two pages for the UV-21R
yet. Until it does, both apps open but have nothing to work with.

## Transmit limits

| Band | Transmit |
|---|---|
| 137-174 MHz | Yes |
| 220-225 MHz | Yes |
| 400-520 MHz | Yes |
| **Airband**, civil (108-137 MHz) and military (225-400 MHz) | **Never.** Receive only |
| Anything else | No |

Every way to transmit goes through the same check: PTT, VOX, the TX tone key and the apps. No setting
turns it off.

> [!WARNING]
> **Update if you have v1.0.2 or earlier.** Those can transmit on part of the airband once `TXINH` is off:
> 136-137 MHz (civil) and 225-260 MHz (military). v1.0.3 blocks both. Until you update, setting `FLOCK` to
> anything but `UNLOCK` closes the gap.

- **Band lock:** `SETTINGS` → `SYSTEM` → `FLOCK`, or **Transmit bands** in the CPS, can only limit it further. It starts unlocked.
- **`TXINH`** in SETTINGS blocks transmitting altogether. Firmware up to and including v1.0.2 sets it back to `ON` at every start. From v1.0.3 it stays as you left it.
- **Phone tones when you press PTT?** Turn off `ANI-TX` in SETTINGS. It is off by default.

You are responsible for what you transmit. Most of these frequencies need a licence.

## Building from source

Needs [Rust](https://rustup.rs) 1.99.1 with the `thumbv7em-none-eabi` target:

```
sh tools/build.sh C:/t/uv21 C:/t/uv21/out PATH_TO_FACTORY_IMAGES
```

`firmware-source` is the AR-5RM firmware with a `uv21r-nrf` feature. The port itself left its AR-5RM
and UV-5RM builds byte for byte the same. The last argument is a folder of Baofeng `.BF` files, such as the ones in
[Baofeng-UV-5RM-5RH-RE](https://github.com/amoxu/Baofeng-UV-5RM-5RH-RE/tree/main/factory_firmware), which the packer
checks itself against. The firmware builds to the same bytes from any folder. Some apps don't, because the folder's
path changes the order of their code.

- [UI builder](tools/build_uis.py): makes the firmware and pictures for every UI.
- [Screen emulator](tools/emulator/README.md): run the screens and apps on a PC.
- [Hardware notes](docs/HARDWARE.md): the pin map and how it was found.
- [CPS builder](cps/build_cps.py): makes `UV-21R_CPS.html` from the
  [AR-5RM Radio Mod CPS](https://github.com/Pyrodrifter/AR-5RM-Radio-Mod#the-cps) page.

## Credits and license

Ported from the [AR-5RM Radio Mod](https://github.com/Pyrodrifter/AR-5RM-Radio-Mod), a fork of the
[UV-5RM Radio Mod](https://github.com/jakegarrett13-afk/UV-5RM-Radio-Mod) by jakegarrett13-afk.

- **Firmware base:** [bf-5rh-firmware-open](https://github.com/sophiel-meow/bf-5rh-firmware-open) and
  [bf-k61-firmware-aura](https://github.com/sophiel-meow/bf-k61-firmware-aura) by sophiel-meow
- **UV-5RM Radio Mod**, its apps, and the [UV-25 Radio Mod](https://github.com/jakegarrett13-afk/UV-25-Radio-Mod)'s
  FD6818 filter, AM and PTT settings: jakegarrett13-afk
- **Wiring reference:** a public copy of the
  [UV-K6 vendor source](https://github.com/cnt7/BAOFENG-UV-K6-Firmware)
- **License:** GPL-3.0, the same as the firmware it's built on. See [LICENSE](LICENSE)

Provided as is, with no warranty. Not affiliated with Baofeng.
