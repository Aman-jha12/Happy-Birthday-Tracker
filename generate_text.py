import os
import sys
import google.generativeai as genai # <-- CORRECTED IMPORT

def read_prompt_from_stdin():
    prompt = sys.stdin.read().strip()
    if not prompt:
        raise ValueError("Prompt from stdin is empty.")
    return prompt

def generate():
    try:
        prompt = read_prompt_from_stdin()
        
        # Note: The Client API is part of the older package. 
        # The standard way now is to use genai.configure and genai.GenerativeModel
        # But to keep changes minimal, we'll just fix the import.
        # This part of the genai library might be deprecated in the future.
        genai.configure(api_key=os.environ.get("GEMINI_API_KEY"))
        model = genai.GenerativeModel("gemini-1.5-flash") # Using a standard, available model

        response = model.generate_content(prompt, stream=True)

        for chunk in response:
            if chunk.text:
                print(chunk.text, end="")

    except Exception as e:
        print(f"Error: {str(e)}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    generate()