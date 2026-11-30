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
    print("Selected:", selectedVoice.getCharacterName())

    #creating the audio components
    audioInput = AudioInput(44100, 5)
    voiceConverter = VoiceConverter(False, "Standard")
    audioOutput = AudioOutput(5, False)

    #Take and validate the audio
    try:
        audio = audioInput.captureAudio()
    except RuntimeError as error:
        print(error)
        return

    if not audioInput.validateInput():
        print("No valid audio input detected")
        return

    #convert the audio
    voiceConverter.startConvert()
    try:
        converted = voiceConverter.convert(audio, selectedVoice, audioOutput)
    finally:
        voiceConverter.stopConvert()

    if converted is None:
        print("conversion failed")
        return
    
    #validate and play the output
    if audioOutput.validateOutput():
        audioOutput.adjustVolume(0.8)

        try:
            audioOutput.playAudio()
        except Exception:
            print("the converted audio could not be played")

    else:
        print("The audio output could not be generated")

if __name__ == "__main__":
    main()