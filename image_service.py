import subprocess
import os
import datetime

def get_zodiac_sign(dob):
    day = dob.day
    month = dob.month
    if (month == 3 and day >= 21) or (month == 4 and day <= 19): return 'Aries'
    if (month == 4 and day >= 20) or (month == 5 and day <= 20): return 'Taurus'
    if (month == 5 and day >= 21) or (month == 6 and day <= 20): return 'Gemini'
    if (month == 6 and day >= 21) or (month == 7 and day <= 22): return 'Cancer'
    if (month == 7 and day >= 23) or (month == 8 and day <= 22): return 'Leo'
    if (month == 8 and day >= 23) or (month == 9 and day <= 22): return 'Virgo'
    if (month == 9 and day >= 23) or (month == 10 and day <= 22): return 'Libra'
    if (month == 10 and day >= 23) or (month == 11 and day <= 21): return 'Scorpio'
    if (month == 11 and day >= 22) or (month == 12 and day <= 21): return 'Sagittarius'
    if (month == 12 and day >= 22) or (month == 1 and day <= 19): return 'Capricorn'
    if (month == 1 and day >= 20) or (month == 2 and day <= 18): return 'Aquarius'
    if (month == 2 and day >= 19) or (month == 3 and day <= 20): return 'Pisces'
    return 'Unknown'

def get_day_with_suffix(date):
    day = int(date.strftime('%d'))
    if 11 <= day <= 13:
        suffix = 'th'
    else:
        suffix = {1: 'st', 2: 'nd', 3: 'rd'}.get(day % 10, 'th')
    return f"{day}{suffix}"

def generate_zodiac_message_ai(zodiac):
    prompt = f"Generate a warm, caring, gender-neutral birthday message under 50 words for a {zodiac}, without using the phrase 'Happy Birthday'."
    result = subprocess.run(
        ["python", "generate_text.py"],
        input=prompt.encode('utf-8'),
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )
    stdout_output = result.stdout.decode('utf-8', errors='replace')
    stderr_output = result.stderr.decode('utf-8', errors='replace')
    if result.returncode != 0:
        raise Exception(f"Subprocess generate_text.py failed.\nSTDOUT:\n{stdout_output}\nSTDERR:\n{stderr_output}")
    return stdout_output.strip()

def generate_birthday_image_with_gemini(name, dob, signage):
    zodiac = get_zodiac_sign(dob)
    birthday = f"{get_day_with_suffix(dob)} of {dob.strftime('%B')}"
    message1 = f"Wishing you a wonderful Birthday on this {birthday}!"
    ai_message = generate_zodiac_message_ai(zodiac)
    
    # --- FINAL, SIMPLIFIED PROMPT ---
    prompt = f"""
    An elegant birthday card for "{name}".
    The card must say: "{message1}"
    It must also say: "{ai_message}"
    It must be signed: "{signage}"
    All text must be clear, readable, and spelled correctly. The style should be professional and warm.
    """

    result = subprocess.run(
        ["python", "generate_image.py"],
        input=prompt.encode('utf-8'),
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )
    stdout_output = result.stdout.decode('utf-8', errors='replace')
    stderr_output = result.stderr.decode('utf-8', errors='replace')
    if result.returncode != 0:
        raise Exception(f"Subprocess generate_image.py failed.\nSTDOUT:\n{stdout_output}\nSTDERR:\n{stderr_output}")

    for line in stdout_output.splitlines():
        if "File saved to:" in line:
            path = line.split("File saved to:")[1].strip()
            return {"path": path, "fileName": os.path.basename(path)}
    
    raise Exception(f"No image file path returned from script. AI Output:\n{stdout_output}")