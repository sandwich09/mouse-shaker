# 🐭 Mouse Shaker

Simple Python script to keep your computer awake by moving the mouse periodically.

## Quick Start

### 1. Install dependency
```bash
pip install pyautogui
```

### 2. Run the script
```bash
python mouse_shaker.py
```

## Options

| Flag | Description | Default |
|------|-------------|---------|
| `-i`, `--interval` | Seconds between shakes | 3 |
| `-d`, `--distance` | Pixels to move mouse | 5 |

### Examples

```bash
# Default: shake every 3 seconds
python mouse_shaker.py

# Shake every 5 seconds
python mouse_shaker.py -i 5

# Shake every 10 seconds with larger movement
python mouse_shaker.py -i 10 -d 10
```

## Stop the Script

Press `Ctrl+C` to stop.
