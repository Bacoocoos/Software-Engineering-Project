import sounddevice as sd
import numpy as np


class AudioOutput:
    def __init__(self, duration, isValid=False, sampleRate=44100):
        self.duration = duration
        self.isValid = isValid
        self.sampleRate = sampleRate
        self.playbackSampleRate = sampleRate
        self.audio = None
        self.volume = 1.0

    def playAudio(self):
        if not self.validateOutput():
            raise RuntimeError("There is no valid converted audio to play")

        sd.play(self.audio * self.volume, samplerate=self.playbackSampleRate)
        sd.wait()

    def stopAudio(self):
        sd.stop()

    def adjustVolume(self, volume):
        self.volume = max(0.0, min(1.0, float(volume)))

    def validateOutput(self):
        if self.audio is None:
            self.isValid = False
        else:
            self.isValid = (
                self.audio.size > 0
                and np.all(np.isfinite(self.audio))
            )
        return self.isValid
