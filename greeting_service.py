import os
from dotenv import load_dotenv
from image_service import generate_birthday_image_with_gemini
from mailer import send_mail
from whatsapp import send_whatsapp

load_dotenv()

def send_greetings(users, college, college_id):
    """
    Main function to send greetings: generate image → upload → email → WhatsApp
    """
    try:
        if not users:
            print("ℹ️ No birthdays today.")
            return

        for user in users:
            try:
                signage = 'HR'
                if college_id == 1:
                    signage = 'Prof.(Dr.) Amal K Ghosh (Principal, NSEC)'
                elif college_id == 2:
                    signage = 'HR TINT'
                else:
                    raise Exception('Not implemented')
                
                while True:
                    print(f"Generating greeting for: {user['name']} ({user['dob']})")
                    # Generate image
                    image_data = generate_birthday_image_with_gemini(str(user['name']).title(), user['dob'], signage)
                    if not image_data or not image_data['path']:
                        print(f"Image generation failed for {user['name']}")
                        continue

                    # Save local copy
                    directory = os.path.dirname(image_data['path'])
                    local_path = os.path.join(directory, f"{user['ID']}.png")
                    os.replace(image_data['path'], local_path)

                    # Opening the image file
                    os.startfile(local_path)

                    send_message = input("Do yout want to send this messsage? (y/n/c) : ")
                    if (send_message.upper() == 'Y'):
                        # Send email

                        send_mail(user, local_path, os.getenv(f"SMTP_{college_id}_USER"), os.getenv(f"SMTP_{college_id}_PASS"))
                        print(f"📧 Email sent to {user['email']}")

                        if college_id == 2:
                            # Send WhatsApp

                            send_whatsapp(user, local_path)
                            print(f"📱 WhatsApp sent to {user['phone']}")

                        print(f"✅ All greetings sent to {user['name']}")
                        break
                    elif (send_message.upper() == 'C'):
                        print(f"❌ All greetings sent cancelled for {user['name']}")
                        break
                    
            except Exception as err:
                print(f"❌ Failed to process {user['name']}: {err}")

        print("🎊 All birthday greetings processed successfully!")

    except Exception as error:
        print(f"❌ Critical error in send_greetings: {error}")