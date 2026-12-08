# Rainbow Orbit Spiral

A rainbow orbit spiral coded in pure Python. Growing circles wind outward in a hypnotic tunnel of color.

Part of the **100 Days of Code** series by **Coding with Vishesh** (@codingwithvishesh).

## Tech
turtle + colorsys

## Setup
pip install pillow numpy imageio imageio-ffmpeg

## Run
```bash
python main.py
```

## Video (auto-saved)
When the drawing finishes, a vertical 1080x1920 (9:16) video named **rainbow_orbit_spiral.mp4** is saved in this same folder, ready to upload as an Instagram Reel.
Recording makes the run take about a minute longer than normal. You can tune it inside `main.py`:
`recorder.start("rainbow_orbit_spiral", every=2)` where a bigger `every` means a shorter video, and `zoom=` makes the drawing bigger or smaller.

## How it works
Every loop draws a bigger circle arc and a short straight line, while the color moves one step around the color wheel. The result is a spiral tunnel from center to edge.

## Follow
Instagram: @codingwithvishesh
