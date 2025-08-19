import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.image import MIMEImage

def send_mail(user, image_path, sender, password):
    """
    Send birthday email with inline greeting card
    """
    msg = MIMEMultipart('related')
    msg['From'] = sender
    msg['To'] = user['email']
    msg['Cc'] = user.get('manager_email', '')
    msg['Subject'] = f"Celebrating a Wonderful You - Happy Birthday!"

    # Email body
    html = f"""
    <img src="cid:image1"/>
    """
    msg.attach(MIMEText(html, 'html'))

    # Attach image inline
    with open(image_path, 'rb') as f:
        img = MIMEImage(f.read(), name='birthday.png')
        img.add_header('Content-ID', '<image1>')
        msg.attach(img)

    # Send email via Gmail
    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
        server.login(sender, password)
        server.send_message(msg)
        print(f"Email sent to {user['email']}")
