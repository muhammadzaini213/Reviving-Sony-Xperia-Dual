#!/usr/bin/env python3
"""Convert a Sony ELF boot image (Xperia M2, msm8226) to the Android boot image format.

    python3 elf2boot.py boot.img boot-android.img

Sony's stock boot image is an ELF file with three segments: kernel, ramdisk and a Qualcomm
device tree table (QCDT). Magisk and most boot image tools only read the "ANDROID!" format.
This script only repacks the same data; it does not change the kernel or the ramdisk.
Tested with firmware 18.6.A.0.182 on one D2302. Test the result with `fastboot boot` first.
"""
import hashlib
import struct
import sys

PAGE = 2048
KERNEL_ADDR, RAMDISK_ADDR, SECOND_ADDR, TAGS_ADDR = 0x8000, 0x2D00000, 0xF00000, 0x1E00000
CMDLINE = (b"androidboot.hardware=qcom user_debug=23 msm_rtb.filter=0x37 "
           b"androidboot.bootdevice=msm_sdcc.1 slub_min_objects=4 build_variant=user msm_rtb.enable=0")


def segments(d):
    if d[:4] != b"\x7fELF":
        sys.exit("Not an ELF boot image (it may already be in the Android format).")
    off, size, count = struct.unpack_from("<I", d, 28)[0], *struct.unpack_from("<HH", d, 42)
    for i in range(count):
        _, start, _, addr, length = struct.unpack_from("<5I", d, off + i * size)
        yield addr, d[start:start + length]


def pad(b):
    return b + b"\0" * (-len(b) % PAGE)


def main(src, dst):
    kernel = ramdisk = dt = None
    for _, blob in segments(open(src, "rb").read()):
        if blob[:4] == b"QCDT":
            dt = blob
        elif blob[:2] == b"\x1f\x8b":
            ramdisk = blob
        elif blob[0x24:0x28] == b"\x18\x28\x6f\x01":
            kernel = blob
    if not (kernel and ramdisk and dt):
        sys.exit("Kernel, ramdisk or device tree not found; this image has another layout.")
    sha = hashlib.sha1()
    for blob in (kernel, ramdisk, b"", dt):
        sha.update(blob)
        sha.update(struct.pack("<I", len(blob)))
    header = struct.pack("<8s10I16s512s32s1024s", b"ANDROID!", len(kernel), KERNEL_ADDR, len(ramdisk),
                         RAMDISK_ADDR, 0, SECOND_ADDR, TAGS_ADDR, PAGE, len(dt), 0, b"", CMDLINE,
                         sha.digest() + b"\0" * 12, b"")
    with open(dst, "wb") as f:
        f.write(pad(header) + pad(kernel) + pad(ramdisk) + pad(dt))
    print(f"kernel {len(kernel)}, ramdisk {len(ramdisk)}, device tree {len(dt)} bytes -> {dst}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(*sys.argv[1:])
