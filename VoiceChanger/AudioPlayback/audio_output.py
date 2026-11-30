class AudioOutput:

    def __init__(self, duration, isValid):
        self.duration = duration
        self.isValid = isValid

    def playAudio(self):
        #play the converted audio
        pass

    def adjustVolume(self, volume):
        #setting the playback volume to whatever given value
        pass

    def validateOutput(self):
        #checking if the audio output is valid.
        return result