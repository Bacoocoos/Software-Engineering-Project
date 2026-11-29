from VoiceRequestHandler.voice_request import VoiceRequest

class User:

    def __init__(self, userID, username):
        self.userID = userID
        self.username = username
        #create and store userId and username

    def selectVoice(self, voice):
        self.voice = voice
        #store the voice here

    def submitRequest(self, name):
        #create voice request with the provided name
        request = VoiceRequest(name)
        return request