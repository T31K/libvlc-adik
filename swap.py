"""Write patched copies of libvlc.so: the 20-byte "OMX.LUMEVideoDecoder" prefix that VLC
trusts for HEVC profiles becomes "OMX.allwinner.video." (same length, same strncmp)."""
import sys

OLD, NEW = b"OMX.LUMEVideoDecoder", b"OMX.allwinner.video."
assert len(OLD) == len(NEW) == 20

for src in sys.argv[1:]:
    data = bytearray(open(src, "rb").read())
    i = data.find(OLD)
    assert i >= 0 and data.find(OLD, i + 1) < 0, f"{src}: expected exactly one match"
    assert data[i + 20] == 0, f"{src}: not a standalone string (next byte {data[i + 20]:#x})"
    print(f"{src}: offset {i:#x}, prev byte {data[i - 1]:#x}, next byte 0x0")
    data[i:i + 20] = NEW
    open(src + ".patched", "wb").write(data)
