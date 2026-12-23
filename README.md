<div align="center">

<img src="docs/screenshots/banner.gif" alt="UV-21R Radio Mod: 30 UIs, apps, games and CPS, with the radio's screens changing style">

**Custom firmware, apps and a PC editor for the Baofeng UV-21R (NRF board)**

[![Latest release](https://img.shields.io/github/v/release/Pyrodrifter/UV-21R-Radio-Mod?label=release&color=ffb020)](https://github.com/Pyrodrifter/UV-21R-Radio-Mod/releases/latest)
[![Board: BF_UV21_HD_V1.1](https://img.shields.io/badge/board-BF__UV21__HD__V1.1-4a5058)](#check-your-radio-first)
[![License: GPL-3.0](https://img.shields.io/badge/license-GPL--3.0-4a5058)](LICENSE)

[![Download](https://img.shields.io/badge/DOWNLOAD-ffb020?style=for-the-badge)](https://github.com/Pyrodrifter/UV-21R-Radio-Mod/releases/latest) [![Install](https://img.shields.io/badge/INSTALL-20262b?style=for-the-badge)](#install) [![Looks](https://img.shields.io/badge/LOOKS-20262b?style=for-the-badge)](#pick-your-look) [![Apps](https://img.shields.io/badge/APPS-20262b?style=for-the-badge)](#apps) [![Keys](https://img.shields.io/badge/KEYS-20262b?style=for-the-badge)](#keys) [![Guides](https://img.shields.io/badge/GUIDES-20262b?style=for-the-badge)](#guides)

<table>
<tr>
<td align="center" width="25%"><h3>30</h3><sub>UIs, made for the upright screen</sub></td>
<td align="center" width="25%"><h3>136</h3><sub>themes</sub></td>
<td align="center" width="25%"><h3>66</h3><sub>startup pictures and animations</sub></td>
<td align="center" width="25%"><h3>18</h3><sub>apps, nine at a time</sub></td>
</tr>
</table>

</div>

## Pick your look

<div align="center">
<img src="docs/screenshots/looks.gif" alt="All 30 home screens in a grid, changing through their four color schemes">
<br><sub>Every UI has its own menus and four color schemes. Eight have run on a real UV-21R, the other 22 🧪 only on a PC</sub>
<br><br>
<img src="docs/screenshots/animations-3d-5.gif" alt="Art startup animations: Fuji, Pop art, Zen, Jellyfish, Golden tree, Deco, Circles, Lanterns, Whale and Soft clock">
<br><sub>10 of the 44 startup animations. There are 22 pictures too, or use your own</sub>
</div>

**[See every look](docs/LOOKS.md)**

## Check your radio first

"UV-21R" is sold with different boards inside. This fits only one, so if yours says anything else, **don't flash it**.

| What to check | This firmware's board |
|---|---|
| Version shown by the factory firmware | `UV21NRF` (tested on `v0.07`) |
| Main board marking | `BF_UV21_HD_V1.1` |
| RF chip | FD6818, not the RDA1846 of the "UV-21R V2" |

> [!WARNING]
> **There is no way back to the factory firmware.** No copy of it has been published. A bad flash can be followed by
> another one, but only with custom firmware. This has been tested on **one radio**. Use it at your own risk.

## Install

You need a Baofeng programming cable and a PC with Chrome or Edge. You can start from the factory firmware.

1. **Get the CPS:** open [UV-21R_CPS.html](UV-21R_CPS.html), select **Download raw file** at the top right, then open the file.
2. **Back up:** on factory firmware, turn the radio on normally, open **Apps & firmware** and select **Back up factory radio**. It saves the channels, not the firmware.
3. **Choose a look:** select **Use this UI** under the one you like.
4. **Flash mode:** plug in the cable. Take the battery out for 10 seconds and put it back. Hold **both side keys below PTT** and turn the radio on. The screen stays dark and the light comes on.
5. **Flash:** tick the box, select **Flash firmware** and choose the cable's port. Don't touch the radio until it's done.
6. **Add the apps:** on the home screen, select **Read slots**, then **Standard nine**, then **Write apps**.

If flashing stops partway, repeat steps 4 and 5. Updating works the same way, and your channels, settings, messages and scores stay.

> [!IMPORTANT]
> **Unplug the cable before you transmit**, and always have an antenna or a dummy load fitted.

<details>
<summary><b>What has been tried on a real radio</b></summary>
<br>

- **Flashing from the CPS:** on a UV-21R that already ran this firmware. Over the factory firmware, only the [command-line tool](docs/INSTALL.md) has been used so far. Both send the same data.
- **Back up factory radio:** only on simulated radios. If it fails, use [one Python command](docs/INSTALL.md#back-up-a-factory-radio).

</details>

## Apps

<table>
<tr>
<td align="center" width="25%"><img src="docs/screenshots/apps/text.png" width="150" alt="The TEXT app"><br><b>TEXT</b><br><sub>Messages between radios</sub></td>
<td align="center" width="25%"><img src="docs/screenshots/apps/chan-mgr.png" width="150" alt="The CHAN MGR app"><br><b>CHAN MGR</b><br><sub>Edit channels on the radio</sub></td>
<td align="center" width="25%"><img src="docs/screenshots/apps/satellite-rx.png" width="150" alt="The SATELLITE RX app"><br><b>SATELLITE RX</b><br><sub>Follow an FM satellite</sub></td>
<td align="center" width="25%"><img src="docs/screenshots/apps/arcade.png" width="150" alt="The ARCADE app"><br><b>ARCADE</b><br><sub>Snake II and two more</sub></td>
</tr>
</table>

There's also FM radio, tone search, weather channels, SSTV, Morse, a toolbox and 15 games in all. The newest nine apps
have only run on a PC so far.

**[See every app and game](docs/APPS.md)**

> [!CAUTION]
> **Never install apps made for the UV-5RM or AR-5RM.** Some drive the RF chip on pins that are keypad lines here.

## Keys

| Key | What it does |
|---|---|
| **OK** (centre) | Mode menu, to choose a band or service\* |
| **VFO/MR** and **A/B** | Frequency or channels, and switch sides |
| Hold **7**, **8** or **9** | Dual watch\*, power, screen brightness\* |
| **Side keys** | Top: your choice. Middle: mode menu. Bottom: A/B |

\* In the UI files, not in the standard v1.0.3 firmware. More in [Using the radio](docs/USING.md).

## Transmit limits

| Band | Transmit |
|---|---|
| 137-174, 220-225 and 400-520 MHz | Yes |
| **Airband**, civil (108-137 MHz) and military (225-400 MHz) | **Never.** Receive only |
| Anything else | No |

PTT, VOX, the TX tone key and the apps all go through this check, and no setting turns it off. You are responsible for
what you transmit. Most of these frequencies need a licence.

> [!WARNING]
> **Update if you have v1.0.2 or earlier.** Once `TXINH` is off, those can transmit on 136-137 MHz (civil airband)
> and 225-260 MHz (military). Until you update, setting `FLOCK` to anything but `UNLOCK` closes the gap.

Does it say `TX PROHIBITED`? See [Transmitting](docs/USING.md#transmitting).

## Guides

<div align="center">
<a href="docs/USING.md"><img src="docs/screenshots/card-using.png" width="32%" alt="Using the radio: keys, transmitting and the CPS"></a>
<a href="docs/APPS.md"><img src="docs/screenshots/card-apps.png" width="32%" alt="Every app and game, with pictures"></a>
<a href="docs/LOOKS.md"><img src="docs/screenshots/card-looks.png" width="32%" alt="UIs, themes and startup art"></a>
<a href="docs/TESTED.md"><img src="docs/screenshots/card-tested.png" width="32%" alt="What has been tested"></a>
<a href="docs/BUILDING.md"><img src="docs/screenshots/card-building.png" width="32%" alt="Building from source"></a>
<a href="docs/HARDWARE.md"><img src="docs/screenshots/card-hardware.png" width="32%" alt="Hardware notes"></a>
</div>

[Using it](docs/USING.md) · [Apps and games](docs/APPS.md) · [Looks](docs/LOOKS.md) · [What has been tested](docs/TESTED.md) · [Command-line install](docs/INSTALL.md) · [Building from source](docs/BUILDING.md) · [Hardware notes](docs/HARDWARE.md)

The CPS is called [BaoForge](https://github.com/Pyrodrifter/Radio-Mod-CPS). It works with other radios too, and there's a Windows app.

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
