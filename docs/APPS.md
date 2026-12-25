# Apps and games

[Back to the README](../README.md)

All 21 apps. The radio holds nine at a time, so choose yours in the CPS.

<table>
<tr>
<td align="center" valign="top" width="33%"><img src="screenshots/apps/settings.png" width="150" alt="The SETTINGS app"><br><b>SETTINGS</b><br>Radio, audio, display, key and system menus</td>
<td align="center" valign="top" width="33%"><img src="screenshots/apps/chan-mgr.png" width="150" alt="The CHAN MGR app"><br><b>CHAN MGR</b><br>Edit, move and sort channels on the radio</td>
<td align="center" valign="top" width="33%"><img src="screenshots/apps/search-qt-scan.png" width="150" alt="The SEARCH/QT SCAN app"><br><b>SEARCH/QT SCAN</b><br>Find a nearby signal's frequency, or a channel's tone</td>
</tr>
<tr>
<td align="center" valign="top" width="33%"><img src="screenshots/apps/fm.png" width="150" alt="The FM app"><br><b>FM</b><br>Broadcast FM with presets and auto-scan</td>
<td align="center" valign="top" width="33%"><img src="screenshots/apps/text.png" width="150" alt="The TEXT app"><br><b>TEXT</b><br>Messages of up to 50 characters between radios, with delivery check</td>
<td align="center" valign="top" width="33%"><img src="screenshots/apps/radio-watch.png" width="150" alt="The RADIO WATCH app"><br><b>RADIO WATCH</b><br>Scan named lists of channels (<a href="#lists-and-passes">needs lists</a>)</td>
</tr>
<tr>
<td align="center" valign="top" width="33%"><img src="screenshots/apps/satellite-rx.png" width="150" alt="The SATELLITE RX app"><br><b>SATELLITE RX</b><br>Follow an FM satellite downlink, with Doppler correction (<a href="#lists-and-passes">needs passes</a>)</td>
<td align="center" valign="top" width="33%"><img src="screenshots/apps/arcade.png" width="150" alt="The ARCADE app"><br><b>ARCADE</b><br>Snake II, Space Impact and Rapid Roll</td>
<td align="center" valign="top" width="33%"><img src="screenshots/apps/puzzles.png" width="150" alt="The PUZZLES app"><br><b>PUZZLES</b><br>Blocks, Minesweeper and 2048</td>
</tr>
<tr>
<td align="center" valign="top" width="33%"><img src="screenshots/apps/weather.png" width="150" alt="The WEATHER app"><br><b>WEATHER</b> 🧪<br>Find the strongest NOAA weather channel and listen</td>
<td align="center" valign="top" width="33%"><img src="screenshots/apps/signal-graph.png" width="150" alt="The SIGNAL GRAPH app"><br><b>SIGNAL GRAPH</b> 🧪<br>Signal strength over time, with two saved readings to compare</td>
<td align="center" valign="top" width="33%"><img src="screenshots/apps/sstv.png" width="150" alt="The SSTV app"><br><b>SSTV</b> 🧪<br>Send a picture from the CPS over the air. Needs a ham license</td>
</tr>
<tr>
<td align="center" valign="top" width="33%"><img src="screenshots/apps/arcade-2.png" width="150" alt="The ARCADE 2 app"><br><b>ARCADE 2</b> 🧪<br>Breakout, Invaders and Road Hopper</td>
<td align="center" valign="top" width="33%"><img src="screenshots/apps/board-games.png" width="150" alt="The BOARD GAMES app"><br><b>BOARD GAMES</b> 🧪<br>Four in a Row, Reversi and Checkers against the radio</td>
<td align="center" valign="top" width="33%"><img src="screenshots/apps/brain-games.png" width="150" alt="The BRAIN GAMES app"><br><b>BRAIN GAMES</b> 🧪<br>Solitaire, Sudoku and Code Breaker</td>
</tr>
<tr>
<td align="center" valign="top" width="33%"><img src="screenshots/apps/toolbox.png" width="150" alt="The TOOLBOX app"><br><b>TOOLBOX</b> 🧪<br>Timers, a calculator and a band guide</td>
<td align="center" valign="top" width="33%"><img src="screenshots/apps/activity-log.png" width="150" alt="The ACTIVITY LOG app"><br><b>ACTIVITY LOG</b> 🧪<br>How often a frequency is used, and when</td>
<td align="center" valign="top" width="33%"><img src="screenshots/apps/morse.png" width="150" alt="The MORSE app"><br><b>MORSE</b> 🧪<br>Silent practice, and a fox beacon that transmits</td>
</tr>
<tr>
<td align="center" valign="top" width="33%"><img src="screenshots/apps/signal.png" width="150" alt="The SIGNAL app"><br><b>SIGNAL</b> 🧪<br>Bass, treble and hiss filters, airband gain, microphone level and power trim</td>
<td align="center" valign="top" width="33%"><img src="screenshots/apps/digital.png" width="150" alt="The DIGITAL app"><br><b>DIGITAL</b> 🧪<br>Send FT8, WSPR, RTTY, text on a waterfall and APRS, as sound over FM. Needs a ham license</td>
<td align="center" valign="top" width="33%"><img src="screenshots/apps/serial.png" width="150" alt="The SERIAL app"><br><b>SERIAL</b> 🧪<br>Control the radio from a computer, or connect a GPS. Needs a ham license to send by APRS</td>
</tr>
</table>

🧪 New. These have only run on a PC so far, not on a radio.

![Snake II, Space Impact, Rapid Roll, Blocks, Minesweeper and 2048 being played](screenshots/games.png)

> [!CAUTION]
> **Never install apps made for the UV-5RM or AR-5RM.** They are laid out for another screen, and some drive the RF
> chip on pins that are keypad lines here.

## SIGNAL, DIGITAL and SERIAL

New, and **not yet tried on a radio**. They passed on simulated radios, with WSJT-X decoding DIGITAL's FT8 and WSPR and
Hamlib talking to PC CONTROL. SIGNAL and SERIAL need firmware v1.1.1 or newer.

- **SIGNAL:** you hear a change at once, and **Menu** saves it for the whole radio. PTT transmits at Low power, so someone
  else can judge your sound. Power trim above 0 goes past the factory calibration: check it into a dummy load first.
- **DIGITAL:** type your call sign, grid and message first. It sends at Low power, on the US 2 m, 1.25 m and 70 cm ham
  bands only, and only after you press **Menu** twice. FT8 and WSPR here are sound over FM, not the usual SSB. Set the
  radio's clock with **0** at an even minute. FT8 TEXT has no room for a call sign, so identify another way.
- **SERIAL, PC CONTROL:** the radio answers as a Kenwood TS-480 at 115200 baud. To test it: `rigctl -m 2028 -r COM7 -s
  115200 f`, with your own port. The computer can only transmit after you press **Menu** on the radio.
- **SERIAL, GPS:** shows position, speed, height and grid from an NMEA receiver, keeps the position for the other apps, and
  can send it by APRS. Everyone can see an APRS position on public maps.

A GPS or microcontroller without power can hold the radio's transmit line down, because it shares a pin with the cable's
data. Power it before you plug it in, and take it out before you switch it off.

## Lists and passes

In the CPS, **Scan lists** fills RADIO WATCH, **Satellite passes** fills SATELLITE RX, **Text messages** holds your drafts
for TEXT, and **SSTV picture** the picture to send. Install the app first, then write its page. These pages haven't been
tried on a real UV-21R yet.
