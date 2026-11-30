class VoiceConverter:

    def __init__(self, isActive, conversionQuality):
        self.isActive = isActive
        self.conversionQuality = conversionQuality

    def startConvert(self):
        self.isActive = True

    def stopConvert(self):
        self.isActive = False

    def convert(self, input, voice, AudioOutput):
        #listen to the conversation, convert the input using the select voice, and send that converted voice to AudioOutput
        return converted
