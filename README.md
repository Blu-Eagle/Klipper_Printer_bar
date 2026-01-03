# KlipperBar 🖨️

A lightweight macOS menu bar utility for Klipper 3D printers. Monitor your print progress in real-time directly from your status bar.

## Features
- **Real-time Progress:** Displays current print percentage in the macOS menu bar.
- **Configurable IP:** Easily set or change your printer's IP address via the app settings.
- **Native Experience:** Stays out of your Dock and lives entirely in the menu bar.
- **Auto-Persistence:** Remembers your printer's IP address across restarts.

## Requirements
- **macOS** (Tested on Monterey and newer)
- **Python 3.8+**
- **Klipper/Moonraker** accessible on your local network

## Installation

### 1. Clone the repository
```bash
git clone [https://github.com/YOUR_USERNAME/KlipperBar.git](https://github.com/YOUR_USERNAME/KlipperBar.git)
cd KlipperBar
```

### 2. install dependencies
```bash
pip install rumps requests py2app
```

### 3. build application
```bash
python3 setup.py py2app
```

### 4. Move to Applications
After the build completes, find KlipperBar.app in the dist/ folder and drag it to your Applications folder.

### 5. USAGE
1. Launch KlipperBar from your Applications.
2. Click the 🖨️ icon in your menu bar and select Settings.
3. Enter your printer's IP address (e.g., 192.168.1.50).
4. The bar will now update every 10 seconds with your print progress.

### 6. Troubleshooting
- Connection Error: Ensure your Mac can "ping" the printer IP and that Moonraker is running on port 7125.
- Authorization: Check your moonraker.conf to ensure your Mac's IP range is in the trusted_clients list.

### License
MIT

