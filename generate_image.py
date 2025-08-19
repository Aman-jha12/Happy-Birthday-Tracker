import sys
import os
import glob
import re
import io
from PIL import Image
import google.generativeai as genai
from dotenv import load_dotenv

def read_prompt():
    return sys.stdin.read().strip()

def save_image_as_png(directory, prefix, index, image_data):
    os.makedirs(directory, exist_ok=True)
    filename = f"{prefix}_{index}.png"
    full_path = os.path.abspath(os.path.join(directory, filename))
    try:
        image = Image.open(io.BytesIO(image_data))
        image.save(full_path, "PNG")
        print(f"File saved to: {full_path}", flush=True)
        return full_path
    except Exception as e:
        print(f"Error saving image with Pillow: {e}", flush=True)
        return None

def get_next_image_index(directory, prefix):
    pattern = os.path.join(directory, f"{prefix}_*.png")
    existing_files = glob.glob(pattern)
    indices = []
    for file in existing_files:
        match = re.search(rf"{re.escape(prefix)}_(\d+)\.png$", file)
        if match:
            indices.append(int(match.group(1)))
    return max(indices) + 1 if indices else 0

def generate_image(prompt):
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("[ERROR] GEMINI_API_KEY not found in environment variables.", flush=True)
        sys.exit(1)
        
    genai.configure(api_key=api_key)
    
    # --- FINAL MODEL CORRECTION ---
    model = genai.GenerativeModel('gemini-1.5-pro-latest')
    
    response = model.generate_content(prompt)

    if response.prompt_feedback.block_reason:
        print(f"[ERROR] Prompt was blocked by safety filters. Reason: {response.prompt_feedback.block_reason}", flush=True)
        sys.exit(1)

    image_data = None
    for part in response.parts:
        if hasattr(part, "inline_data") and part.inline_data.data:
            image_data = part.inline_data.data
            break

    if not image_data:
        print("[ERROR] No image data received. The AI may have sent a text reply instead:", flush=True)
        for part in response.parts:
            if hasattr(part, "text"):
                print(f"AI Text Response: {part.text}", flush=True)
        sys.exit(1)

    output_dir = "generated"
    prefix = "birthday"
    image_counter = get_next_image_index(output_dir, prefix)
    
    image_path = save_image_as_png(
        output_dir,
        prefix,
        image_counter,
        image_data
    )
    
    if not image_path:
        print("[ERROR] Failed to save the converted image.", flush=True)
        sys.exit(1)

    return [image_path]

def main():
    prompt = read_prompt()
    if not prompt:
        print("[ERROR] Prompt not provided.", flush=True)
        sys.exit(1)

    image_paths = generate_image(prompt)
    if not image_paths:
        print("[ERROR] Image generation failed.", flush=True)
        sys.exit(1)

if __name__ == "__main__":
    main()