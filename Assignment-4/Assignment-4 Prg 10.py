class EmailNotification:
    def send(self):
        print("Sending Email Notification")


class SMSNotification:
    def send(self):
        print("Sending SMS Notification")


def notify(obj):
    obj.send()


email = EmailNotification()
sms = SMSNotification()

notify(email)
notify(sms)