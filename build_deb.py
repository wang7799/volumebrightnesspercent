#!/usr/bin/env python3
"""Build deb package for VolumeBrightnessPercent plugin"""
import os
import tarfile
import gzip
import io

def build_deb():
    deb_dir = os.path.join(os.getcwd(), "packages")
    os.makedirs(deb_dir, exist_ok=True)

    # Control data
    control_data = """Package: com.axs.volumebrightnesspercent
Name: 音量亮度百分比显示
Version: 5.2.0-1
Architecture: iphoneos-arm
Description: 音量亮度百分比显示
Maintainer: Axs
Author: Axs
Section: Axs-Tweaks
Depends: mobilesubstrate, preferenceloader
Icon: https://axs66.github.io/pro/icon/volumebrightnesspercent.png
Sileodepiction: https://axs66.github.io/pro/sileodepiction/volumebrightnesspercent/js.json
"""

    layout_dir = os.path.join(os.getcwd(), "layout")
    deb_path = os.path.join(deb_dir, "com.axs.volumebrightnesspercent_5.2.0-1_iphoneos-arm.deb")

    # Create control.tar.gz
    control_buf = io.BytesIO()
    with tarfile.open(fileobj=control_buf, mode='w:gz') as tar:
        # Add control file
        info = tarfile.TarInfo(name="./control")
        control_bytes = control_data.encode('utf-8')
        info.size = len(control_bytes)
        info.mode = 0o644
        info.mtime = 0
        tar.addfile(info, io.BytesIO(control_bytes))

    # Create data.tar.gz with layout files
    data_buf = io.BytesIO()
    with tarfile.open(fileobj=data_buf, mode='w:gz') as tar:
        if os.path.exists(layout_dir):
            for root, dirs, files in os.walk(layout_dir):
                for file in files:
                    filepath = os.path.join(root, file)
                    arcname = "./" + os.path.relpath(filepath, layout_dir).replace(os.sep, '/')
                    tar.add(filepath, arcname=arcname)

    # Create debian-binary
    deb_binary = b"2.0\n"

    # Write deb package (ar archive format)
    with open(deb_path, 'wb') as deb:
        # ar magic
        deb.write(b"!<arch>\n")

        def write_ar_member(name, data):
            name_bytes = name.encode('ascii')[:15]
            if len(name_bytes) > 15:
                name_bytes = name_bytes[:15] + b'/'
            name_field = name_bytes + b'\n'
            name_field = name_field.ljust(16, b' ')
            timestamp = b'0'.ljust(12, b' ')
            owner = b'0'.ljust(6, b' ')
            group = b'0'.ljust(6, b' ')
            mode = b'644'.ljust(8, b' ')
            size = str(len(data)).encode().ljust(10, b' ')
            end = b'`\n'
            header = name_field + timestamp + owner + group + mode + size + end
            deb.write(header)
            deb.write(data)
            if len(data) % 2 == 1:
                deb.write(b'\n')

        write_ar_member("./debian-binary", deb_binary)
        write_ar_member("./control.tar.gz", control_buf.getvalue())
        write_ar_member("./data.tar.gz", data_buf.getvalue())

    print(f"Deb package created: {deb_path}")
    print(f"Size: {os.path.getsize(deb_path)} bytes")

    # Verify package
    with open(deb_path, 'rb') as f:
        magic = f.read(8)
        if magic == b"!<arch>\n":
            print("✓ Valid deb archive format")
        else:
            print("✗ Invalid deb archive format")

if __name__ == "__main__":
    build_deb()
