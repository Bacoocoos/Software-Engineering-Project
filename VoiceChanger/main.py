from VoiceChangerInterface.user import User, VoiceChangerGUI
from VoiceSelection.character_voice import CharacterVoice


def main():
    user = User(1, "player")

    # The original character choices are retained. Additional presets provide
    # different signal-processing effects through the same voice-selection flow.
    voices = [
        CharacterVoice(0, "Normal", True, "Normal"),
        CharacterVoice(1, "Deep", True, "Deep"),
        CharacterVoice(2, "High Pitch", True, "High Pitch"),
        CharacterVoice(3, "Robot", True, "Robot"),
        CharacterVoice(4, "Echo", True, "Echo"),
        CharacterVoice(5, "Char A", True, "Char A"),
        CharacterVoice(6, "Char B", True, "Char B"),
        CharacterVoice(7, "Char C", False, "Char C"),
    ]

    app = VoiceChangerGUI(user, voices)
    app.run()


if __name__ == "__main__":
    main()
