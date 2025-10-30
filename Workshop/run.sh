#!/bin/bash
set -e

echo "[*] Updating package lists..."
sudo apt update

echo "[*] Installing system packages..."
sudo apt install -y python3 python3-pip python3-dev build-essential \
                   gdb wget curl git unzip

echo "[*] Installing Python packages..."
python3 -m pip install --upgrade pip
python3 -m pip install pygame pyinstaller frida frida-tools

echo "[*] Installing EDB Debugger..."
# Try apt first
if ! command -v edb &> /dev/null
then
    echo "[*] EDB not found, installing..."
    sudo apt install -y edb-debugger || echo "[!] EDB apt install failed, try manual download from https://github.com/eteran/edb-debugger/releases"
else
    echo "[*] EDB already installed"
fi

echo "[*] Installing pwndbg for gdb enhancements (optional)..."
if [ ! -d "$HOME/pwndbg" ]; then
    git clone https://github.com/pwndbg/pwndbg.git "$HOME/pwndbg"
    cd "$HOME/pwndbg"
    ./setup.sh
    cd -
else
    echo "[*] pwndbg already installed"
fi

echo "[*] All tools installed!"
echo "You can now run Stage 1, 2, and 3 challenges."
