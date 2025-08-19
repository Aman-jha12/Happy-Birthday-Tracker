import os
import pywhatkit as kit

def send_whatsapp(user, image_path):
    """
    Send WhatsApp message with image using pywhatkit (requires WhatsApp Web login)
    - Opens browser tab, sends message automatically
    """
    phone = user['phone']
    name = user['name']

    # Message text
    message = f"Happy Birthday {name} from Techno India Group!"

    # Ensure image exists
    if not os.path.exists(image_path):
        raise FileNotFoundError(f"Image not found: {image_path}")

    # Send image with caption
    kit.sendwhats_image(
        receiver=f'+91{phone}',
        img_path=image_path,
        caption=message,
        wait_time=20,
        tab_close=True,
        close_time=10
    )

    print(f"WhatsApp message scheduled for {phone} with image: {image_path}")
