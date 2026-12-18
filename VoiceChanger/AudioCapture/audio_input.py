import sounddevice as sd
import numpy as np


class AudioInput:
    def __init__(self, sampleRate, duration):
        self.sampleRate = sampleRate
        self.duration = duration
        self.audio = None

    def captureAudio(self):
        try:
            self.audio = sd.rec(
                int(self.duration * self.sampleRate),
                samplerate=self.sampleRate,
                channels=1,
                dtype="float32"
            )
            sd.wait()
            return self.audio
        except Exception as error:
            self.audio = None
            raise RuntimeError("Could not record audio. Check your microphone and its permissions.") from error

    def validateInput(self):
        if self.audio is None:
            return False
        return (
            self.audio.size > 0
            and np.all(np.isfinite(self.audio))
            and np.max(np.abs(self.audio)) > 0.01
        )
