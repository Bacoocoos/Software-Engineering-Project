import sounddevice as sd
import numpy as np

class AudioOutput:

    def __init__(self, duration, isValid, sampleRate = 44100):
        self.duration = duration
        self.isValid = isValid
        self.sampleRate = sampleRate
        self.audio = None
        self.volume = 1.0

    def playAudio(self):
        if self.audio is not None:
            print("Playing converted audio")

            sd.play(
                self.audio * self.volume,
                samplerate = self.sampleRate
            )
            sd.wait()

            print("Playback complete")

    def adjustVolume(self, volume):
        self.volume = max(0.0, min(1.0, volume))

    def validateOutput(self):
        if self.audio is None:
            self.isValid = False
        else:
            self.isValid = (
                self.audio.size > 0
                and np.all(np.isfinite(self.audio))
            )

        return self.isValid