# Whack A Potato Auto Player

A minimal, highly effective Python auto clicker specifically written to beat the browser based "Whack A Potato" game by monitoring screen pixels for potato colors and firing rapid mouse clicks.

## Features

- Define custom bounding boxes for screen capture
- Rapid color sampling and threshold detection
- Automated mouse clicks targeting the exact position of recognized elements
- Zero configuration necessary once bounding box matches your browser layout

## Tech Stack

- Python
- `pyautogui` (screen capture and mouse control)
- `keyboard` (for exit hotkey)

## Prerequisites

- Python 3.8 or higher

## Installation

1. Clone this repository:
```bash
git clone https://github.com/Naguroka/WhackAPotato.git
cd WhackAPotato
```

2. Install dependencies:
```bash
pip install pyautogui keyboard
```

## Usage

**Run the auto player:**
```bash
python clicker.py
```

Ensure your browser is open and the game is visible within the hardcoded coordinate range. You may need to edit the coordinates in `clicker.py` to match the exact resolution and positioning of your browser window.

Hold `q` to stop the script safely.

## Project Structure

```
WhackAPotato/
  clicker.py      # Screenshot parsing and click logic
```