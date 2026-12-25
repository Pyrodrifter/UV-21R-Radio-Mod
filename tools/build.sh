#!/bin/sh
# Build the UV-21R firmware and its apps. Run from the repository folder:
#   sh tools/build.sh WORK_DIR OUT_DIR [FACTORY_BF_DIR]
# Use a short WORK_DIR such as C:/t/uv21 on Windows, where long paths break linking.
# FACTORY_BF_DIR holds Baofeng .BF files that wrap_bf.py checks itself against; without it you
# get the plain .bin and the apps, but no .BF.
set -e
[ $# -ge 2 ] || { sed -n '2,7s/^# //p' "$0"; exit 1; }
work=$1 out=$2 factory=$3
here=$(cd "$(dirname "$0")" && pwd)
src=$here/../firmware-source
mkdir -p "$work/elf" "$out/apps"
work=$(cd "$work" && pwd) out=$(cd "$out" && pwd)
command -v cygpath >/dev/null && work=$(cygpath -m "$work") && out=$(cygpath -m "$out")

cd "$src"
RUSTFLAGS="-C link-arg=-Tlink.x -C link-arg=--icf=all -C llvm-args=-enable-machine-outliner=always" \
    cargo +1.99.1 build --release --no-default-features --features uv21r-nrf --target-dir "$work/fw"
python "$here/elf2bin.py" "$work/fw/thumbv7em-none-eabi/release/bf5rh-fw" "$out/UV-21R_NRF.bin"
[ -z "$factory" ] || python "$here/wrap_bf.py" "$out/UV-21R_NRF.bin" "$out/UV-21R_NRF.BF" "$factory"

# --cfg uv21r gives apps this radio's screen and RF chip pins.
for app in settings/menu settings/radio settings/system textapp chanmgr qtscan2 search2 radiowatch satrx fm \
    arcade/arcmenu arcade/snakeii arcade/spaceimp arcade/rapidroll \
    puzzles/puzmenu puzzles/blocks puzzles/mines puzzles/twenty48 weather siggraph sstv actlog \
    arcade2/arc2menu arcade2/breakout arcade2/invaders arcade2/hopper boards/brdmenu boards/fourrow boards/reversi boards/checkers \
    brain/brnmenu brain/solitaire brain/sudoku brain/codebreak toolbox/toolmenu toolbox/timers toolbox/rfcalc toolbox/bandguide \
    morse/morsemenu morse/mkey morse/mbeacon signal digital/digmenu digital/weak digital/textmodes digital/aprspage \
    serial/sermenu serial/cat serial/gps; do
    name=$(basename "$app")
    (cd "apps/$app" && RUSTFLAGS="-C link-arg=-Tapp.x -C link-arg=--nmagic --cfg uv21r" \
        cargo +1.99.1 build --release --target thumbv7em-none-eabi --target-dir "$work/$name")
    cp "$work/$name/thumbv7em-none-eabi/release/$name" "$work/elf/$name"
done
python "$here/pack_apps.py" . "$work/elf" "$out/apps" \
    "SETTINGS" "TEXT" "CHAN MGR" "SEARCH/QT SCAN" "RADIO WATCH" "SATELLITE RX" "ARCADE" "PUZZLES" "FM" \
    "WEATHER" "SIGNAL GRAPH" "ACTIVITY LOG" "TOOLBOX" "SSTV" "MORSE" "ARCADE 2" "BOARD GAMES" "BRAIN GAMES" "SIGNAL" "DIGITAL" "SERIAL"
