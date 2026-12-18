class CharacterVoice:
    """A selectable voice preset used by the voice transformation pipeline."""

    def __init__(self, voiceID, characterName, availability, effectType=None):
        self.voiceID = voiceID
        self.characterName = characterName
        self.availability = availability
        self.effectType = effectType or characterName

    def isAvailable(self):
        return self.availability

    def getCharacterName(self):
        return self.characterName

    def getEffectType(self):
        return self.effectType
