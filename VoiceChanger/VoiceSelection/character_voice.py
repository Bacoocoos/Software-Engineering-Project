class CharacterVoice:

    def __init__(self, voiceID, characterName, availability):
        self.voiceID = voiceID
        self.characterName = characterName
        self.availability = availability
    #receive and store those values

    def isAvailable(self):
        return self.availability

    def getCharacterName(self):
        return self.characterName
