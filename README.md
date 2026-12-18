# VoiceChanger

## Description

VoiceChanger is a Python desktop application that records a short microphone sample, applies a selectable audio effect, and plays the transformed recording. The interface is built with Tkinter. The effects are lightweight signal-processing presets; they are not AI voice cloning or real-time voice conversion.

## Requirements

- Python 3.10 or newer
- Microphone
- Speakers or headphones
- NumPy
- sounddevice
- Tkinter (included with most standard Python installations; some Linux distributions package it separately)

## Setup

From the repository directory:

```bash
cd VoiceChanger
python -m venv .venv
```

Activate the environment on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

On macOS/Linux:

```bash
source .venv/bin/activate
```

Install the Python dependencies:

```bash
python -m pip install numpy sounddevice
```

## Run the application

From inside the `VoiceChanger` directory, run:

```bash
python main.py
```

1. Choose an available effect from the dropdown.
2. Click **Record (5 seconds)** and speak into your microphone.
3. Wait for the recording and conversion to finish.
4. Click **Play** to hear the transformed recording.
5. Adjust playback volume with the slider.

## Available effects

- Normal - plays the original recording without an added effect.
- Deep - lowers playback pitch and plays the recording more slowly.
- High Pitch - raises playback pitch and plays the recording faster.
- Robot - applies ring modulation for an electronic sound.
- Echo - mixes delayed copies of the recording into the original.
- Char A and Char B - retained prototype character presets with different modulation effects.
- Char C - remains unavailable to demonstrate selection validation and error handling.

## Troubleshooting

### Microphone recording fails

- Make sure the microphone is connected and selected as the system input device.
- Check that the operating system allows Python to access the microphone.
- Confirm that `sounddevice` is installed in the active virtual environment.

### No sound during playback

- Check the system output device and volume.
- Connect speakers or headphones.
- Try another available audio output device.

### Tkinter cannot be imported

Tkinter is included with most Windows and macOS Python installations. On some Linux distributions, install the system package for Tkinter (for example, `python3-tk`).

## Project structure

```text
VoiceChanger/
├── AudioCapture/
│   └── audio_input.py
├── AudioPlayback/
│   └── audio_output.py
├── VoiceChangerInterface/
│   └── user.py
├── VoiceRequestHandler/
│   └── voice_request.py
├── VoiceSelection/
│   └── character_voice.py
├── VoiceTransformationPipeline/
│   └── voice_converter.py
└── main.py
```

## Current limitations

- Recording uses a fixed five-second duration.
- Effects are basic signal-processing effects rather than realistic character voice models.
- Processing is performed after recording, not continuously in real time.
- Voice requests are not permanently stored.
