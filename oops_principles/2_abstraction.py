# Abstraction

# Reducing the complexity by hiding the unecessary details.

class EmailService:

    def __connect(self):
        print("connecting to the email")
    
    def _authencate(self):
        print("Authencating...")
    
    def __disconnect(self):
        print("disconnecting...")
        print("disconnected")
    
    def send_email(self):
        self.__connect()
        self._authencate()
        print("sending email")
        self.__disconnect()

email = EmailService()
email.send_email()