import os
import datetime
from image_service import generate_birthday_image_with_gemini
from dotenv import load_dotenv

load_dotenv()

def run_test():
    print("--- Starting Image Generation Test ---")
    
    # Using the new name you requested for the test
    test_user_name = "Mrs. Srabani Saha Chakraborty"
    test_user_dob = datetime.date(1985, 10, 26)
    test_signage = "Principal, TINT"

    print(f"Testing with name: {test_user_name}")

    try:
        image_data = generate_birthday_image_with_gemini(
            test_user_name,
            test_user_dob,
            test_signage
        )

        if image_data and image_data.get("path"):
            image_path = image_data["path"]
            print(f"✅ Success! Image generated at: {image_path}")
            
            print("Opening image for visual inspection...")
            os.startfile(image_path)
        else:
            print("❌ Error: Image generation did not return a valid path.")

    except Exception as e:
        print(f"❌ An error occurred during the test: {e}")

    print("--- Test Finished ---")

if __name__ == "__main__":
    run_test()