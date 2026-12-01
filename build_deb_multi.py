#!/usr/bin/env python3
"""Build deb packages for Rootless and Roothide variants"""
import os
import tarfile
import gzip
import io
import shutil

def build_deb(scheme, version_suffix=""):
    """Build a deb package for the given scheme (rootless or roothide)"""
    
    deb_dir = os.path.join(os.getcwd(), "packages")
    os.makedirs(deb_dir, exist_ok=True)

    # Control data - different for each scheme
    if scheme == "roothide":
        package_name = "com.axs.volumebrightnesspercent.roothide"
        display_name = "音量亮度百分比显示 (Roothide)"
        deb_filename = f"com.axs.volumebrightnesspercent_5.2.0-1_roothide_iphoneos-arm.deb"
    else:
        package_name = "com.axs.volumebrightnesspercent"
        display_name = "音量亮度百分比显示 (Rootless)"
        deb_filename = f"com.axs.volumebrightnesspercent_5.2.0-1_rootless_iphoneos-arm.deb"

    control_data = f"""Package: {package_name}
Name: {display_name}
Version: 5.2.0-1
Architecture: iphoneos-arm
Description: {display_name}
Maintainer: Axs
Author: Axs
Section: Axs-Tweaks
Depends: mobilesubstrate, preferenceloader
Icon: https://axs66.github.io/pro/icon/volumebrightnesspercent.png
Sileodepiction: https://axs66.github.io/pro/sileodepiction/volumebrightnesspercent/js.json
"""

    layout_dir = os.path.join(os.getcwd(), "layout", scheme)
    deb_path = os.path.join(deb_dir, deb_filename)

    # Create layout directory if it doesn't exist
    if not os.path.exists(layout_dir):
        os.makedirs(layout_dir, exist_ok=True)
        
        # Create preference loader plist
        pref_loader_dir = os.path.join(layout_dir, "Library", "PreferenceLoader", "Preferences")
        os.makedirs(pref_loader_dir, exist_ok=True)
        prefs_content = """<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>cell</key><string>PSLinkCell</string>
    <key>label</key><string>音量亮度百分比显示</string>
    <key>icon</key><string>AxsVolumeBrightnessPercent.png</string>
    <key>bundle</key><string>AxsVolumeBrightnessPercentPrefs</string>
</dict>
</plist>"""
        with open(os.path.join(pref_loader_dir, "AxsVolumeBrightnessPercentPrefs.plist"), 'w') as f:
            f.write(prefs_content)

        # Create MobileSubstrate tweak plist
        ms_dir = os.path.join(layout_dir, "Library", "MobileSubstrate", "DynamicLibraries")
        os.makedirs(ms_dir, exist_ok=True)
        tweak_plist = """<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Filter</key>
    <dict>
        <key>Bundles</key>
        <array><string>com.apple.springboard</string></array>
    </dict>
</dict>
</plist>"""
        with open(os.path.join(ms_dir, "AxsVolumeBrightnessPercent.plist"), 'w') as f:
            f.write(tweak_plist)

    # Create control.tar.gz
    control_buf = io.BytesIO()
    with tarfile.open(fileobj=control_buf, mode='w:gz') as tar:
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

    print(f"[{scheme}] Deb package created: {deb_path}")
    print(f"[{scheme}] Size: {os.path.getsize(deb_path)} bytes")
    return deb_path

if __name__ == "__main__":
    # Build both variants
    rootless_path = build_deb("rootless")
    roothide_path = build_deb("roothide")
    
    print("\n✓ Both deb packages built successfully!")
    print(f"  Rootless: {rootless_path}")
    print(f"  Roothide: {roothide_path}")
