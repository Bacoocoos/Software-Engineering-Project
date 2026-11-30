from VoiceRequestHandler.voice_request import VoiceRequest
import uuid

class User:

    def __init__(self, userID, username):
        self.userID = userID
        self.username = username
        self.voice = None
        #create and store userId and username

    def selectVoice(self, voice):
        self.voice = voice
        #store the voice here

    def submitRequest(self, name):
        requestID = str(uuid.uuid4())
        request = VoiceRequest(requestID, name, "Pending")
        return request