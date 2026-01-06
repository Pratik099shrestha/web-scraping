import smtplib
import ssl


class Email:
    def send(self, message):
        host = "smtp.gmail.com"
        port = 465

        username = "pratikshrestha099@gmail.com"
        password = "emdm opqb ctpb nppf"
        receiver = "pratikshrestha099@gmail.com"

        context = ssl.create_default_context()

        with smtplib.SMTP_SSL(host, port, context=context) as server:
            server.login(username, password)
            message = f"New event {message}"
            server.sendmail(username, receiver, message)