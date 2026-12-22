"""Install or update the UV-21R's apps over the programming cable.

  python tools/install_apps.py COM7 apps BACKUP_DIR
  python tools/install_apps.py --test IMAGE.bin apps BACKUP_DIR    the same, on a 2 MB storage image

Have the radio on at its normal screen, not in flash mode. Every app slot is read and saved to
BACKUP_DIR first. An app that is already on the radio is replaced where it is and keeps its saved data
(messages, scores, pass plans). A new one goes into the next slot that holds no app. Nothing is written
if they don't all fit. SETTINGS is permanent: it is never removed, and a radio without it has to get it too.
Each slot is read back and compared. Channels and settings aren't touched.
"""
import glob
import os
import sys

from cps_tool import APP_ERASE, APP_WRITE, CHUNK, ERASE_TIMEOUT, READ_RAW, SLOT_COUNT, SLOT_SIZE, Cps

SLOT_BASE, RAW = 0x14C000, 64
ORDER = ["SETTINGS", "TEXT", "CHAN MGR", "SEARCH/QT SCAN", "RADIO WATCH", "SATELLITE RX", "ARCADE", "PUZZLES", "FM"]
# Bytes an app keeps for itself at the end of its slot.
KEEP = {"TEXT": 512, "RADIO WATCH": 512, "SATELLITE RX": 4096, "ARCADE": 4096, "PUZZLES": 4096}


class Image:
    """A storage image that behaves like the radio's flash: erase sets bits, writes only clear them."""

    def __init__(self, path):
        self.data = bytearray(open(path, "rb").read())
        self.slot = 0

    def send(self, cmd, addr, data=b"", timeout=0):
        if cmd == READ_RAW:
            return cmd, addr, bytes(self.data[addr * RAW:(addr + 1) * RAW])
        if cmd == APP_ERASE:
            self.slot = SLOT_BASE + addr * SLOT_SIZE
            self.data[self.slot:self.slot + SLOT_SIZE] = b"\xff" * SLOT_SIZE
        elif cmd == APP_WRITE:
            for i, value in enumerate(data):
                self.data[self.slot + addr + i] &= value
        return cmd, addr, b""

    def end(self):
        pass


def name_of(data):
    return data[12:28].split(b"\0")[0].decode("ascii", "replace") if data[:4] == b"OVL1" else ""


def read_slot(radio, slot):
    start = (SLOT_BASE + slot * SLOT_SIZE) // RAW
    return b"".join(radio.send(READ_RAW, start + i)[2] for i in range(SLOT_SIZE // RAW))


def main():
    args = sys.argv[1:]
    test = args[:1] == ["--test"]
    if len(args) != 3 + test:
        raise SystemExit(__doc__)
    port, app_dir, backup_dir = args[test:]
    new = {}
    for path in glob.glob(os.path.join(app_dir, "*.app")):
        data = open(path, "rb").read()
        name = name_of(data)
        if not name or len(data) > SLOT_SIZE - KEEP.get(name, 0):
            raise SystemExit(f"{path} isn't an app that fits a slot")
        new[name] = data
    if not new:
        raise SystemExit(f"no .app files in {app_dir}")
    os.makedirs(backup_dir, exist_ok=True)
    if glob.glob(os.path.join(backup_dir, "slot*.bin")):
        raise SystemExit(f"{backup_dir} already holds a backup; choose another folder")

    radio = Image(port) if test else Cps(port)
    slots = []
    for slot in range(SLOT_COUNT):
        slots.append(read_slot(radio, slot))
        with open(os.path.join(backup_dir, f"slot{slot}.bin"), "wb") as f:
            f.write(slots[slot])
        print(f"slot {slot}: {name_of(slots[slot]) or '(no app)'}, saved")
    names = [name_of(data) for data in slots]
    plan = {names.index(name): name for name in new if name in names}
    free = [slot for slot, name in enumerate(names) if not name]
    fresh = sorted((n for n in new if n not in names), key=lambda n: (ORDER.index(n) if n in ORDER else len(ORDER), n))
    if len(fresh) > len(free):
        raise SystemExit(f"no free slot for {', '.join(fresh[len(free):])}; nothing was written")
    plan.update(zip(free, fresh))
    if "SETTINGS" not in names and "SETTINGS" not in new:
        raise SystemExit("SETTINGS is permanent and this radio doesn't have it. Add settings.app; nothing was written")

    for slot, name in sorted(plan.items()):
        old, data, keep = slots[slot], new[name], KEEP.get(name, 0)
        want = bytearray(data.ljust(SLOT_SIZE, b"\xff"))
        if keep and names[slot] == name:
            want[-keep:] = old[-keep:]
        if old == want or names[slot] == name and old[:len(data)] == data:
            print(f"slot {slot}: {name} is up to date")
            continue
        radio.send(APP_ERASE, slot, b"", ERASE_TIMEOUT)
        for off in range(0, SLOT_SIZE, CHUNK):
            part = bytes(want[off:off + CHUNK])
            if part != b"\xff" * CHUNK:
                radio.send(APP_WRITE, off, part)
        if read_slot(radio, slot) != want:
            raise SystemExit(f"slot {slot}: {name} read back wrong. Run this again; the old slot is in {backup_dir}")
        print(f"slot {slot}: {name} written and verified")
    radio.end()
    if test:
        with open(port + ".out", "wb") as f:
            f.write(radio.data)
    print("done")


if __name__ == "__main__":
    main()
