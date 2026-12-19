#!/usr/bin/env bash
# Build local (Debian 12 / Ubuntu 24.04 com internet). Uso: ./build.sh
set -euo pipefail
cd "$(dirname "$0")"
sudo apt-get update && sudo apt-get install -y live-build xorriso squashfs-tools debootstrap python3 librsvg2-bin imagemagick
python3 tools/gen_assets.py
# splash do bootloader do live (isolinux/grub) com a arte DBLG
[ -d config/bootloaders ] || cp -r /usr/share/live/build/bootloaders config/bootloaders
rsvg-convert -w 640 -h 480 config/includes.chroot/usr/share/dblg/grub-bg.svg -o config/bootloaders/isolinux/splash.png 2>/dev/null || true
rsvg-convert -w 1920 -h 1080 config/includes.chroot/usr/share/dblg/grub-bg.svg -o config/bootloaders/grub-pc/splash.png 2>/dev/null || true
sudo lb clean --purge || true
sudo lb config
df -h .
sudo nohup lb build > build.log 2>&1 &
echo "Build em background. Acompanhe: tail -f build.log"
wait
ISO=$(ls -1 *.iso | head -1)
mv "$ISO" dblg-os-sherlockers-amd64.iso
sha256sum dblg-os-sherlockers-amd64.iso | tee dblg-os-sherlockers-amd64.iso.sha256
ls -lh dblg-os-sherlockers-amd64.iso; df -h .
