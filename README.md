# Stop-Motion Capture System

ENGR 1050 Final Project | University of Pennsylvania | Fall 2026

## Overview

Our project integrates a Raspberry Pi, Camera Module, and physical pushbutton to create a stop-motion capture system. Python manages hardware input, image acquisition, and sequential file storage, while FFmpeg converts selected image sequences into videos.

## Results

| Demonstration | Frames | Frame rate | Duration |
|---|---:|---:|---:|
| Demo 1 | 26 | 5 fps | 5.2 s |
| Demo 2 | 22 | 5 fps | 4.4 s |

## Repository structure

- `index.html` — Project overview
- `components.html` — Hardware and software components
- `demo.html` — Final demonstrations and evaluation
- `style.css` — Website styling
- `code/stop_motion.py` — Python capture program
- `media/` — Project photographs and videos

## Attribution

This project was adapted from the Raspberry Pi Foundation's [Push Button Stop Motion](https://projects.raspberrypi.org/en/projects/push-button-stop-motion/0) project, licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

Our implementation extends the original workflow through software debouncing, press-and-release detection, automatic directory creation, filename collision handling, and selective video rendering.

The website structure is based on the ENGR 1050 final project template.