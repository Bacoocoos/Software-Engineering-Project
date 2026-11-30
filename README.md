# Voice Changer

## Description

This project is a python-based voice changer prototype that allows the user to select a video game character voice, record their own audio through a microphone, apply the selected audio effect, and play back the converted audio in real-time. The current implementation however uses only a basic audio modulation effect, real-time processing planned for future development.

## Requirements

- Python 3.10 or newer
- Microphone
- Speaker or Headphones
- NumPy
- Sounddevice

## Project Setup

### 1. Clone the repository

Open a terminal and run:

	git clone https://github.com/Bacoocoos/Software-Engineering-Project

### 2. Navigate to the project directory

	cd Software-Engineering-Project/VoiceChanger

### 3. Create a virtual environment 

	python -m venv .venv

### 4. Activate the virtual environment

on Windows:

	.venv\Scripts\Activate.ps1

on Mac/Linux:

	source .venv/bin/activate

### 5. Install dependencies

	python -m pip install numpy sounddevice

## Running the application

From inside the VoiceChanger directory, run:

	python main.py

The application will display the available character voices.

1. Select a character voice by entering its corresponding number
2. Speak into your microphone when the recording prompt appears.
3. Wait for the recording to finish.
4. The application will apply the selected effect.
5. The converted audio will play through your default audio output device

## Available Character Voices

- Char A - available
- Char B - available
- Char C - currently unavailable (This is used to demonstrate exception-handling)

## Troubleshooting

### Microphone recording fails:

- Make sure your microphone is connected.
- Check that python or your terminal has microphone permissions.
- Make sure your microphone is selected as the default recording/input device.

Missing Python dependencies:

Run:

	python -m pip install numpy sounddevice

## Current Limitations

- The current conversion only uses a basic audio modulation effect instead of a realistic character voice replication
- Character-specific voice models are not yet implemented
- A graphical user interface is not yet implemented
- User requests are not yet permanently stored
