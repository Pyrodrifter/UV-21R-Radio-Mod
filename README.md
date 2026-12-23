<div align="center">

<img src="docs/screenshots/banner.gif" alt="UV-21R Radio Mod: firmware, apps, looks and CPS, with the radio's screens changing">

**Custom firmware, 18 apps and a PC editor for the Baofeng UV-21R (NRF board)**

[![Latest release](https://img.shields.io/github/v/release/Pyrodrifter/UV-21R-Radio-Mod?label=release&color=ffb020)](https://github.com/Pyrodrifter/UV-21R-Radio-Mod/releases/latest)
[![Board: BF_UV21_HD_V1.1](https://img.shields.io/badge/board-BF__UV21__HD__V1.1-4a5058)](#check-your-radio-first)
[![License: GPL-3.0](https://img.shields.io/badge/license-GPL--3.0-4a5058)](LICENSE)

[![Download](https://img.shields.io/badge/DOWNLOAD-ffb020?style=for-the-badge)](https://github.com/Pyrodrifter/UV-21R-Radio-Mod/releases/latest) [![Install](https://img.shields.io/badge/INSTALL-20262b?style=for-the-badge)](#install) [![Apps](https://img.shields.io/badge/APPS-20262b?style=for-the-badge)](#apps) [![Looks](https://img.shields.io/badge/LOOKS-20262b?style=for-the-badge)](#make-it-yours) [![Keys](https://img.shields.io/badge/KEYS-20262b?style=for-the-badge)](#keys) [![Guides](https://img.shields.io/badge/GUIDES-20262b?style=for-the-badge)](#guides)

</div>

- **Made for this radio:** every screen fits the upright display, and all its keys work.
- **Names you can read:** the channel name is the biggest thing on the home screen.
- **18 apps**, nine at a time, from channel editing to Snake.
- **Your own look:** 30 UIs with four color schemes each, and startup pictures and animations.

> [!WARNING]
> **There is no way back to the factory firmware.** No copy of it has been published. A bad flash can be followed by
> another one, but only with custom firmware. This has been tested on **one radio**. Use it at your own risk.

## Check your radio first

"UV-21R" is sold with different boards inside, and this fits only one of them.

| What to check | This firmware's board |
|---|---|
| Version shown by the factory firmware | `UV21NRF` (tested on `v0.07`) |
| Main board marking | `BF_UV21_HD_V1.1` |
| RF chip | FD6818 |

If yours says anything else, **don't flash it**. The "UV-21R V2" with an RDA1846 chip is a different radio.

## Install

You need a Baofeng programming cable, a PC with Chrome or Edge, and one file. You can start from the factory firmware.

1. **Get the CPS:** open [UV-21R_CPS.html](UV-21R_CPS.html), select **Download raw file** at the top right, then open the file in Chrome or Edge.
2. **Choose a look:** open **Apps & firmware** and select **Use this UI** under the one you like.
3. **Flash mode:** plug in the cable. Take the battery out for 10 seconds and put it back. Hold **both side keys below PTT** and turn the radio on. The screen stays dark and the light comes on.
4. **Flash:** tick the box, select **Flash firmware** and choose the cable's port. Don't touch the radio until it's done.
5. **Add the apps:** when the radio shows its home screen, select **Read slots**, then **Standard nine**, then **Write apps**.

![The flashing steps in the CPS](docs/screenshots/cps-flash.png)

To update later, do the same again. Your channels, settings, messages and scores stay.

> [!TIP]
> **Still on factory firmware? Save a copy of its channels first.** Turn the radio on normally and select
> **Back up factory radio** on the same page. It doesn't save the factory firmware itself. The button is new and has only been tested against simulated radios,
> so if it fails, use [one Python command](docs/INSTALL.md#back-up-a-factory-radio).

> [!NOTE]
> The CPS has flashed a real UV-21R that already ran this firmware. Over the factory firmware, only the
> [command-line tool](docs/INSTALL.md) has been used so far. Both send the same data to the radio's bootloader.

> [!IMPORTANT]
> **Unplug the cable before you transmit**, and always have an antenna or a dummy load fitted.

If flashing stops partway, repeat steps 3 and 4. You can also do it all [from the command line](docs/INSTALL.md).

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
<tr>
<td align="center" valign="top" width="33%"><img src="docs/screenshots/apps/weather.png" width="150" alt="The WEATHER app"><br><b>WEATHER</b> 🧪<br>Find the strongest NOAA weather channel and listen</td>
<td align="center" valign="top" width="33%"><img src="docs/screenshots/apps/signal-graph.png" width="150" alt="The SIGNAL GRAPH app"><br><b>SIGNAL GRAPH</b> 🧪<br>Signal strength over time, with two saved readings to compare</td>
<td align="center" valign="top" width="33%"><img src="docs/screenshots/apps/sstv.png" width="150" alt="The SSTV app"><br><b>SSTV</b> 🧪<br>Send a picture from the CPS over the air. Needs a ham license</td>
</tr>
<tr>
<td align="center" valign="top" width="33%"><img src="docs/screenshots/apps/arcade-2.png" width="150" alt="The ARCADE 2 app"><br><b>ARCADE 2</b> 🧪<br>Breakout, Invaders and Road Hopper</td>
<td align="center" valign="top" width="33%"><img src="docs/screenshots/apps/board-games.png" width="150" alt="The BOARD GAMES app"><br><b>BOARD GAMES</b> 🧪<br>Four in a Row, Reversi and Checkers against the radio</td>
<td align="center" valign="top" width="33%"><img src="docs/screenshots/apps/brain-games.png" width="150" alt="The BRAIN GAMES app"><br><b>BRAIN GAMES</b> 🧪<br>Solitaire, Sudoku and Code Breaker</td>
</tr>
<tr>
<td align="center" valign="top" width="33%"><img src="docs/screenshots/apps/toolbox.png" width="150" alt="The TOOLBOX app"><br><b>TOOLBOX</b> 🧪<br>Timers, a calculator and a band guide</td>
<td align="center" valign="top" width="33%"><img src="docs/screenshots/apps/activity-log.png" width="150" alt="The ACTIVITY LOG app"><br><b>ACTIVITY LOG</b> 🧪<br>How often a frequency is used, and when</td>
<td align="center" valign="top" width="33%"><img src="docs/screenshots/apps/morse.png" width="150" alt="The MORSE app"><br><b>MORSE</b> 🧪<br>Silent practice, and a fox beacon that transmits</td>
</tr>
</table>

🧪 New. These have only run on a PC so far, not on a radio.

<div align="center">
<img src="docs/screenshots/games.png" width="800" alt="Snake II, Space Impact, Rapid Roll, Blocks, Minesweeper and 2048 being played">
</div>

> [!CAUTION]
> **Never install apps made for the UV-5RM or AR-5RM.** They are laid out for another screen, and some drive the RF
> chip on pins that are keypad lines here.

### Lists and passes

In the CPS, **Scan lists** fills RADIO WATCH, **Satellite passes** fills SATELLITE RX, **Text messages** holds your drafts
for TEXT, and **SSTV picture** the picture to send. Install the app first, then write its page. These pages haven't been
tried on a real UV-21R yet.

## Make it yours

<div align="center">
<img src="docs/screenshots/uis.png" alt="The Reticle, Glacier, Pebble, Original, Yetifeng and Kestrel home screens">
<br><br>
<img src="docs/screenshots/uis-new.png" alt="The Whisper, Beacon, Cockpit, Halo, Rescue, Starship, Dotboard and Mochi home screens">
<img src="docs/screenshots/uis-new-2.png" alt="The Nixie, Stencil, Topo, Duplex, Terminal, Poster, Metro and Blueprint home screens">
<img src="docs/screenshots/uis-new-3.png" alt="The Quartz, Carousel, Quest, Boarding, Outrun, Comic, Cassette and Dusk home screens">
<br><sub>30 UIs, each in any theme. The top six have been tried on a real UV-21R. Duplex and Quartz have too, the other 22 🧪 only on a PC</sub>
<br><br>
<img src="docs/screenshots/animations-3d-5.gif" alt="Art startup animations: Fuji, Pop art, Zen, Jellyfish, Golden tree, Deco, Circles, Lanterns, Whale and Soft clock">
<br><sub>10 of the 44 startup animations. There are 22 pictures too, or use your own</sub>
</div>

**[See all the looks and startup art](docs/LOOKS.md)**

## The CPS

CHIRP no longer works with the radio after flashing. **[UV-21R_CPS.html](UV-21R_CPS.html)** takes its place: one offline
file that edits channels, settings, side keys and looks, installs apps and flashes firmware. It's called BaoForge, works
with other radios too, and there's a Windows app. Its source is in [its own project](https://github.com/Pyrodrifter/Radio-Mod-CPS).

![The CPS with the nine apps chosen](docs/screenshots/cps.png)

1. Open the file you downloaded in the [install steps](#install).
2. Turn the radio on, plug in the cable, choose **Read radio** and pick the cable's port.
3. Make your changes and write them. It saves a backup of the radio first.

## Keys

<div align="center">
<img src="docs/screenshots/home.png" width="800" alt="Transmitting, the mode menu, scanning, and typing a frequency">
<br><sub>Transmitting, the mode menu, scanning, and typing a frequency</sub>
</div>

| Key | What it does |
|---|---|
| **OK** (centre) | Mode menu, to choose a band or service. In menus and apps it's OK\* |
| **VFO/MR** and **A/B** | Frequency or channels, and switch sides |
| Hold **7** | Dual watch on or off\* |
| Hold **8** | Power: Low, Mid or High |
| Hold **9** | Screen brightness\* |
| **Top side key** | Your choice in `SETTINGS` → `KEYS` |
| **Middle side key** | Mode menu |
| **Bottom side key** | A/B. **Hold** for VFO/MR, also inside apps |

\* In the UI files. In v1.0.3, OK is always the same as MENU, and holding 7 or 9 does nothing special.

Hold PTT for a moment: a press shorter than 0.04 s is ignored.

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
> and 225-260 MHz (military). v1.0.3 blocks both. Until you update, setting `FLOCK` to anything but `UNLOCK` closes the gap.

- **Stricter band lock:** `SETTINGS` → `SYSTEM` → `FLOCK`, or **Transmit bands** in the CPS.
- **`TX PROHIBITED`?** Set `TXINH` to `OFF` in SETTINGS. Up to v1.0.2 it goes back to `ON` at every start. If it still says so, the frequency is outside the limits above or the battery is low.
- **Phone tones when you press PTT?** Turn off `ANI-TX` in SETTINGS.

## Guides

<div align="center">
<a href="docs/LOOKS.md"><img src="docs/screenshots/card-looks.png" width="24%" alt="UIs, themes and startup art"></a>
<a href="docs/TESTED.md"><img src="docs/screenshots/card-tested.png" width="24%" alt="What has been tested"></a>
<a href="docs/BUILDING.md"><img src="docs/screenshots/card-building.png" width="24%" alt="Building from source"></a>
<a href="docs/HARDWARE.md"><img src="docs/screenshots/card-hardware.png" width="24%" alt="Hardware notes"></a>
</div>

[Command-line install](docs/INSTALL.md) · [Looks](docs/LOOKS.md) · [What has been tested](docs/TESTED.md) · [Building from source](docs/BUILDING.md) · [Hardware notes](docs/HARDWARE.md)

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
