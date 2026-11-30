from VoiceChangerInterface.user import User
from VoiceSelection.character_voice import CharacterVoice
from AudioCapture.audio_input import AudioInput
from VoiceTransformationPipeline.voice_converter import VoiceConverter
from AudioPlayback.audio_output import AudioOutput

def main():

    #create the user
    user = User(1, "player")

    #create available character voices
    voices = [
        CharacterVoice(1, "Char A", True),
        CharacterVoice(2, "Char B", True),
        CharacterVoice(3, "Char C", False)
    ]

    #display the available voices
    print("Character Voices Available:")

    for index, voice in enumerate(voices):
        print(f"{index + 1}. {voice.getCharacterName()}")

    #Ask the user to pick a voice
    try:
        choice = int(input("Select a Voice: "))
    except ValueError:
        print("Please enter a valid number")
        return

    #verify the selection
    if choice < 1 or choice > len(voices):
        print("Invalid selection")
        return

    selectedVoice = voices[choice - 1]

    if not selectedVoice.isAvailable():
        print("This voice is currently not available.")
        return

    user.selectVoice(selectedVoice)

    #creating the audio components
    audioInput = AudioInput(44100, 5)
    voiceConverter = VoiceConverter(False, "Standard")
    audioOutput = AudioOutput(5, False)

    #Take and validate the audio
    audio = audioInput.captureAudio()

    if not audioInput.validateInput():
        print("No valid audio input detected")
        return

    #convert the audio
    voiceConverter.startConvert()
    converted = voiceConverter.convert(audio, selectedVoice, audioOutput)

    #validate and output the audio
    if audioOutput.validateOutput():
        audioOutput.playAudio()
    else:
        print("The audio output could not be generated and played")

    voiceConverter.stopConvert()

if __name__ == "__main__":
    main()