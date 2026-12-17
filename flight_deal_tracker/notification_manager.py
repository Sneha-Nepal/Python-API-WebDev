from twilio.rest import Client

class NotificationManager():
    "Manage notifications from Twilio"

    def __init__(self, sid, auth):
        self.account_sid = sid
        self.auth_token = auth

    def notification_sender(self, message_to_send, to_num, from_num):
        "Send notifications after getting cheapest flight through Twilio API"
        client = Client(self.account_sid, self.auth_token)
        message = client.messages.create(
            to=to_num,
            from_=from_num,
            body="sms_appointment_reminders",   # Message to send variable is here but for trial, I can't modify the message.
        )
        res = message.sid
        return res
