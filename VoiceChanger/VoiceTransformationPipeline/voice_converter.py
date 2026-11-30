import numpy as np

class VoiceConverter:

    def __init__(self, isActive, conversionQuality):
        self.isActive = isActive
        self.conversionQuality = conversionQuality

    def startConvert(self):
        self.isActive = True

    def stopConvert(self):
        self.isActive = False

    def convert(self, input, voice, AudioOutput):
        if not self.isActive:
            return None
        
        samples = input.flatten()

        frequency = 30 + (int(voice.voiceID) % 3) * 10
        time = np.arange(len(samples)) / audioOutput.sampleRate

        effect = 0.7 + 0.3 * np.sin(2 * np.pi * frequency * time)

        converted = samples * effect

        audioOutput.audio = converted
        audioOutput.isValid = True

        return converted