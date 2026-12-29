# What has been tested

[Back to the README](../README.md)

What has run on a real radio, and what hasn't.

| Status | What |
|---|---|
| **Checked on the radio** | FM, VHF and UHF receive, airband AM, FM broadcast, transmit with voice on VHF and UHF, every key, the light, the red and green LEDs, switching off, and saving settings and channels |
| **Checked on the radio** | The CPS: reading and writing channels, settings, themes, the startup picture, a startup animation and an app, each read back and compared, and flashing the firmware |
| **Checked on the radio** | Reticle, Glacier, Pebble, Original, Yetifeng and Kestrel, each flashed in turn: the screens, the centre key and the hold keys work, and channels, settings and apps read back intact |
| **Checked on the radio, in v1.1.1** | The standard firmware, which is Reticle: receive and transmit work, and channels, settings and apps stayed the same |
| **Simulated only, in v1.1.1** | The other 29 UIs, the faster scanning and dual watch, and the longer battery save. The figures for them come from the simulator |
| **With PTT, into a dummy load** | The airband block, in v1.0.3: the radio refuses to transmit on 136-137 and 225-260 MHz, and an SDR saw nothing there. The check in the finished firmware was also run on 480,000 frequencies from 0 to 1,200 MHz |
| **Not measured** | **Transmit power.** Low, Mid and High use the radio's own factory calibration and Baofeng's drive settings, but nobody has put a power meter on it. Only Low has been listened to |
| **Simulated radios only** | The CPS's **Back up factory radio** button |
| **Not tested** | **Flashing a radio with factory firmware from the CPS.** The CPS has flashed a UV-21R that already ran this firmware. The first flash, over the factory firmware, was done with the command-line tool. Both send the same data to the radio's bootloader |
| **Not tested** | **The low-battery limit.** Below about 6.0 V the radio shows `TX PROHIBITED` instead of transmitting, by the same rule as Baofeng's UV-K6 firmware. It hasn't been tried with a flat battery |
| **Simulated only** | The apps marked 🧪 in [the app list](APPS.md), and the CPS's **Text messages**, **Scan lists**, **Satellite passes** and **SSTV picture** pages for the UV-21R |
| **Checked on the radio** | Duplex's home screen and keys, before it got menus of its own |
| **Simulated only** | The four color schemes of each UI. Every one was drawn by the firmware's own code on a PC |
| **Started on the radio** | Quartz with its own menus: it starts, and channels and apps read back unchanged |
| **Simulated only** | The other 22 newer UIs: Whisper, Beacon, Cockpit, Halo, Rescue, Starship, Dotboard, Mochi, Nixie, Stencil, Topo, Terminal, Poster, Metro, Blueprint, Carousel, Quest, Boarding, Outrun, Comic, Cassette and Dusk. Also Duplex's new menus, and the small layout fixes made in Glacier, Pebble, Yetifeng and Kestrel after they ran on the radio |
| **Not tested** | TEXT, RADIO WATCH, SATELLITE RX, SSTV, MORSE, SIGNAL, DIGITAL and SERIAL on the air |
| **Simulated only, new in v1.2.0** | Fixes: PTT after a visit to an airband channel, the other side's frequency overwritten when saving, busy lock with dual watch, apps sending on a receive-only channel, scanning through 560-740 MHz, the clock during long tasks, and leftovers on the Boarding screen |
| **Simulated only, new in v1.2.0** | Home screens of their own for 25 UIs, a squelch that opens faster and levels that work outside the factory tables. The released files themselves, standard one included, have only run in the simulator. There, their transmit check was run on 480,000 frequencies from 0 to 1,200 MHz, and it blocks the airband |
| **Not released** | The app PROBE, which is only in the source |
| **Checked on the radio, in a build before v1.2.0** | Reticle with nine bug fixes, among them narrow channels that were sent wide, side keys under key lock, busy lock and VOX with battery save, and settings lost in a power cut; and a battery icon that doesn't flicker |
