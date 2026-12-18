from VoiceRequestHandler.voice_request import VoiceRequest
import uuid
import threading
import tkinter as tk
from tkinter import ttk, messagebox

from AudioCapture.audio_input import AudioInput
from AudioPlayback.audio_output import AudioOutput
from VoiceSelection.character_voice import CharacterVoice
from VoiceTransformationPipeline.voice_converter import VoiceConverter


class User:
    def __init__(self, userID, username):
        self.userID = userID
        self.username = username
        self.voice = None

    def selectVoice(self, voice):
        self.voice = voice

    def submitRequest(self, name):
        requestID = str(uuid.uuid4())
        return VoiceRequest(requestID, name, "Pending")


class VoiceChangerGUI:
    """Tkinter interface for recording, transforming, and playing audio."""

    SAMPLE_RATE = 44100
    RECORD_SECONDS = 5

    def __init__(self, user, voices):
        self.user = user
        self.voices = voices
        self.audio_input = AudioInput(self.SAMPLE_RATE, self.RECORD_SECONDS)
        self.audio_output = AudioOutput(self.RECORD_SECONDS, False, self.SAMPLE_RATE)
        self.converter = VoiceConverter(False, "Standard")
        self.is_recording = False

        self.root = tk.Tk()
        self.root.title("VoiceChanger")
        self.root.geometry("510x510")
        self.root.minsize(460, 460)
        self.root.configure(bg="#202532")

        self.voice_var = tk.StringVar(value="Normal")
        self.status_var = tk.StringVar(value="Ready. Select an effect and record your voice.")
        self.volume_var = tk.DoubleVar(value=80)
        self._build_interface()

    def _build_interface(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TFrame", background="#202532")
        style.configure("TLabel", background="#202532", foreground="#f1f5f9", font=("Segoe UI", 10))
        style.configure("Title.TLabel", font=("Segoe UI", 23, "bold"), foreground="#ffffff")
        style.configure("Subtitle.TLabel", foreground="#aab4c5")
        style.configure("TButton", font=("Segoe UI", 10, "bold"), padding=9)
        style.configure("TCombobox", padding=7)

        frame = ttk.Frame(self.root, padding=24)
        frame.pack(fill="both", expand=True)

        ttk.Label(frame, text="VoiceChanger", style="Title.TLabel").pack(anchor="w")
        ttk.Label(frame, text="Record • Transform • Playback", style="Subtitle.TLabel").pack(anchor="w", pady=(2, 22))

        ttk.Label(frame, text="Choose a voice effect").pack(anchor="w", pady=(0, 7))
        self.voice_box = ttk.Combobox(
            frame,
            textvariable=self.voice_var,
            values=[voice.getCharacterName() for voice in self.voices],
            state="readonly"
        )
        self.voice_box.pack(fill="x", pady=(0, 8))
        self.voice_box.set("Normal")

        ttk.Label(
            frame,
            text="Normal, Deep, High Pitch, Robot, Echo, Char A, or Char B",
            style="Subtitle.TLabel"
        ).pack(anchor="w", pady=(0, 20))

        controls = ttk.Frame(frame)
        controls.pack(fill="x", pady=4)
        self.record_button = ttk.Button(controls, text="Record (5 seconds)", command=self.start_recording)
        self.record_button.pack(side="left", fill="x", expand=True, padx=(0, 6))
        self.play_button = ttk.Button(controls, text="Play", command=self.play_audio, state="disabled")
        self.play_button.pack(side="left", fill="x", expand=True, padx=(6, 0))

        ttk.Label(frame, text="Playback volume").pack(anchor="w", pady=(24, 5))
        volume = ttk.Scale(frame, from_=0, to=100, variable=self.volume_var, command=self._volume_changed)
        volume.pack(fill="x")

        ttk.Separator(frame).pack(fill="x", pady=22)
        ttk.Label(frame, text="Status").pack(anchor="w")
        status = tk.Label(
            frame,
            textvariable=self.status_var,
            bg="#2b3445",
            fg="#e2e8f0",
            font=("Segoe UI", 10),
            padx=12,
            pady=14,
            wraplength=430,
            justify="left"
        )
        status.pack(fill="x", pady=(7, 0))

        ttk.Label(
            frame,
            text="Audio effects are signal-processing presets, not AI voice cloning.",
            style="Subtitle.TLabel",
            wraplength=430
        ).pack(anchor="w", pady=(18, 0))

    def _selected_voice(self):
        selected_name = self.voice_var.get()
        for voice in self.voices:
            if voice.getCharacterName() == selected_name:
                if not voice.isAvailable():
                    raise ValueError(f"{selected_name} is currently unavailable.")
                return voice
        raise ValueError("Please select an available voice effect.")

    def start_recording(self):
        if self.is_recording:
            return
        try:
            selected_voice = self._selected_voice()
        except ValueError as error:
            messagebox.showwarning("Voice unavailable", str(error))
            return

        self.user.selectVoice(selected_voice)
        self.is_recording = True
        self.record_button.configure(state="disabled")
        self.play_button.configure(state="disabled")
        self.status_var.set(f"Recording for {self.RECORD_SECONDS} seconds... Speak into your microphone.")
        threading.Thread(target=self._record_and_convert, args=(selected_voice,), daemon=True).start()

    def _record_and_convert(self, selected_voice):
        try:
            audio = self.audio_input.captureAudio()
            if not self.audio_input.validateInput():
                raise RuntimeError("No usable audio was detected. Check your microphone and try speaking louder.")

            self.converter.startConvert()
            try:
                converted = self.converter.convert(audio, selected_voice, self.audio_output)
            finally:
                self.converter.stopConvert()

            if converted is None or not self.audio_output.validateOutput():
                raise RuntimeError("The voice effect could not be applied.")

            self.root.after(0, self._recording_finished, None)
        except Exception as error:
            self.root.after(0, self._recording_finished, str(error))

    def _recording_finished(self, error):
        self.is_recording = False
        self.record_button.configure(state="normal")
        if error:
            self.status_var.set("Recording failed.")
            messagebox.showerror("Audio error", error)
            return
        self.play_button.configure(state="normal")
        self.status_var.set(f"Recording converted using '{self.voice_var.get()}'. Press Play to listen.")

    def _volume_changed(self, _value=None):
        self.audio_output.adjustVolume(self.volume_var.get() / 100.0)

    def play_audio(self):
        if not self.audio_output.validateOutput():
            messagebox.showinfo("Nothing to play", "Record audio before trying to play it.")
            return
        self._volume_changed()
        self.play_button.configure(state="disabled")
        self.status_var.set("Playing converted audio...")
        threading.Thread(target=self._play_in_background, daemon=True).start()

    def _play_in_background(self):
        try:
            self.audio_output.playAudio()
            self.root.after(0, lambda: self._playback_finished(None))
        except Exception as error:
            self.root.after(0, lambda: self._playback_finished(str(error)))

    def _playback_finished(self, error):
        self.play_button.configure(state="normal")
        if error:
            self.status_var.set("Playback failed.")
            messagebox.showerror("Playback error", error)
        else:
            self.status_var.set("Playback complete. You can record another sample.")

    def run(self):
        self.root.mainloop()
