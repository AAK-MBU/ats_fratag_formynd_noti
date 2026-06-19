"""This module contains a single function for sending emails using the SMTP protocol."""

import smtplib
from dataclasses import dataclass
from email.message import EmailMessage
from io import BytesIO


@dataclass
class EmailAttachment:
    """A simple dataclass representing an email attachment."""

    file: BytesIO
    file_name: str


def send_email(
    receiver: str | list[str],
    sender: str,
    subject: str,
    body: str,
    smtp_server: str,
    smtp_port: int,
    html_body: bool = False,
) -> None:
    """Send an email using the SMTP protocol.

    Args:
        receiver: The email or list of emails to send the message to.
        sender: The sender email of the message.
        subject: The message subject.
        body: The message body.
        smtp_server: The name of the smtp server.
        smtp_port: The port of the smtp server.
        html_body: Wether the body is html or just plain text. Defaults to False.
        attachments: A list of Attachment objects. Defaults to None.
    """
    msg = EmailMessage()
    msg["to"] = receiver
    msg["from"] = sender
    msg["subject"] = subject

    # Set body
    if html_body:
        msg.set_content("Please enable HTML to view this message.")
        msg.add_alternative(body, subtype="html")
    else:
        msg.set_content(body)

    # Send message
    with smtplib.SMTP(smtp_server, smtp_port) as smtp:
        smtp.starttls()
        smtp.send_message(msg)
