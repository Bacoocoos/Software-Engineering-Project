class VoiceRequest:

    def __init__(self, requestID, characterName, status):
        self.requestID = requestID
        self.characterName = characterName
        self.status = status

    def submit(self):
        self.status = "Submitted"

    def updateStatus(self, status):
        self.status = status