# Using the radio

[Back to the README](../README.md)

![Transmitting, the mode menu, scanning, and typing a frequency](screenshots/home.png)

## Keys

| Key | What it does |
|---|---|
| **OK** (centre) | Mode menu, to choose a band or service. In menus and apps it's OK |
| **VFO/MR** and **A/B** | Frequency or channels, and switch sides |
| Hold **7** | Dual watch on or off |
| Hold **8** | Power: Low, Mid or High |
| Hold **9** | Screen brightness |
| **Top side key** | Your choice in `SETTINGS` → `KEYS` |
| **Middle side key** | Mode menu |
| **Bottom side key** | A/B. **Hold** for VFO/MR, also inside apps |

Hold PTT for a moment: a press shorter than 0.04 s is ignored.

## Transmitting

Unplug the cable first, and always have an antenna or a dummy load fitted. The bands are in the
[transmit limits](../README.md#transmit-limits).

- **Stricter band lock:** `SETTINGS` → `SYSTEM` → `FLOCK`, or **Transmit bands** in the CPS.
- **`TX PROHIBITED`?** Set `TXINH` to `OFF` in SETTINGS. Up to v1.0.2 it goes back to `ON` at every start. If it still says so, the frequency is outside the limits above or the battery is low.
- **Phone tones when you press PTT?** Turn off `ANI-TX` in SETTINGS.

## Listening to the airband

Drawing the screen can be heard as small pops in an AM station. So while one plays, the screen stands still: the signal
meter keeps its last reading, and the RX sign stays lit. Press any key, and it updates for about 3 seconds. Apps still draw while they
are open, so listen from the home screen for the cleanest sound.

## Changing channels and settings

CHIRP no longer works with the radio after flashing. [BaoForge](https://github.com/Pyrodrifter/Radio-Mod-CPS) takes its place.

![BaoForge with nine apps chosen for a UV-21R](screenshots/cps.png)

1. Open [BaoForge on its website](https://pyrodrifter.github.io/Radio-Mod-CPS/app/) in Chrome or Edge, and choose **UV-21R NRF** at the top.
2. Turn the radio on, plug in the cable, select **Read radio** and pick the cable's port.
3. Make your changes and write them. It saves a backup of the radio first.
