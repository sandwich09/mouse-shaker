#!/usr/bin/env python3
"""
Mouse Shaker - Keeps your computer awake by moving the mouse periodically.
"""

import pyautogui
import time
import argparse
import random

# Disable PyAutoGUI fail-safe (optional - move mouse to corner to stop)
pyautogui.FAILSAFE = True


def shake_mouse(distance: int = 5):
    """Move the mouse slightly to simulate activity."""
    # Get current position
    x, y = pyautogui.position()
    
    # Random small movement
    dx = random.randint(-distance, distance)
    dy = random.randint(-distance, distance)
    
    # Move and return
    pyautogui.moveTo(x + dx, y + dy, duration=0.1)
    pyautogui.moveTo(x, y, duration=0.1)


def main():
    parser = argparse.ArgumentParser(
        description="Mouse Shaker - Move mouse periodically to prevent sleep"
    )
    parser.add_argument(
        "-i", "--interval",
        type=float,
        default=3.0,
        help="Interval between shakes in seconds (default: 3)"
    )
    parser.add_argument(
        "-d", "--distance",
        type=int,
        default=5,
        help="Maximum distance to move mouse in pixels (default: 5)"
    )
    
    args = parser.parse_args()
    
    print(f"🐭 Mouse Shaker Started!")
    print(f"   Interval: {args.interval} seconds")
    print(f"   Distance: {args.distance} pixels")
    print(f"   Press Ctrl+C to stop")
    print("-" * 40)
    
    try:
        shake_count = 0
        while True:
            shake_mouse(args.distance)
            shake_count += 1
            print(f"🔄 Shake #{shake_count} at {time.strftime('%H:%M:%S')}")
            time.sleep(args.interval)
    except KeyboardInterrupt:
        print(f"\n✅ Stopped after {shake_count} shakes. Goodbye!")


if __name__ == "__main__":
    main()
