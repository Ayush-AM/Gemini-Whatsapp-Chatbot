import requests # Import the requests library for making HTTP calls
import json     # Import json for handling JSON data

# Note: The API key is left as an empty string as per instructions.
# The Canvas environment will provide it at runtime.
# For local testing, replace "AIzaSyBTFWwrM18Irdka_4pcA8Ed7aC2zZQxU-c" with your actual Gemini API key.
# IMPORTANT: For production, use environment variables to store your API key!
API_KEY = "AIzaSyBTFWwrM18Irdka_4pcA8Ed7aC2zZQxU-c"
GEMINI_API_URL = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={API_KEY}"

command = '''
[20:30, 12/6/2024] Ayush: jo sunke coding ho sake?
[20:30, 12/6/2024] Vedant Logan Das: https://www.youtube.com/watch?v=DzmG-4-OASQ
[20:30, 12/6/2024] Vedant Logan Das: ye
[20:30, 12/6/2024] Vedant Logan Das: https://www.youtube.com/watch?v=DzmG-4-OASQ
[20:31, 12/6/2024] Ayush: This is hindi
[20:31, 12/6/2024] Ayush: send me some english songs
[20:31, 12/6/2024] Ayush: but wait
[20:31, 12/6/2024] Ayush: this song is amazing
[20:31, 12/6/2024] Ayush: so I will stick to it
[20:31, 12/6/2024] Ayush: send me some english song also
[20:31, 12/6/2024] Vedant Logan Das: hold on
[20:31, 12/6/2024] Ayush: I know what you are about to send
[20:32, 12/6/2024] Ayush: 😂
[20:32, 12/6/2024] Vedant Logan Das: https://www.youtube.com/watch?v=ar-3chBG4NU
ye hindi English mix hai but best hai
[20:33, 12/6/2024] Ayush: okok
[20:33, 12/6/2024] Vedant Logan Das: Haan
'''

headers = {
    'Content-Type': 'application/json'
}

# Construct the messages payload for the Gemini API
payload = {
    "contents": [
        # System instruction: This sets the persona for Ayush
        # Crucially, we've changed "You analyze chat history and respond like Ayush"
        # to "Your goal is to continue the conversation in the provided chat history as Ayush, responding directly to the last message."
        {"role": "user", "parts": [{"text": "You are a person named Ayush who speaks Hindi and English. You are from India. You are friendly and gentle. Your goal is to continue the conversation in the provided chat history as Ayush, responding directly to the last message."}]},
        # Another instruction for formatting
        {"role": "user", "parts": [{"text": "Do not start your message with timestamps or any other prefix like '[21:02, 12/6/2024]'. Just give the text message."}]},
        # The actual chat history for the AI to respond to
        {"role": "user", "parts": [{"text": command}]}
    ]
}

try:
    # Make the POST request to the Gemini API
    response = requests.post(GEMINI_API_URL, headers=headers, data=json.dumps(payload))
    response.raise_for_status() # Raise an exception for HTTP errors (4xx or 5xx)

    result = response.json()

    # Parse the response to get the generated text
    if result.get('candidates') and len(result['candidates']) > 0 and \
       result['candidates'][0].get('content') and \
       result['candidates'][0]['content'].get('parts') and \
       len(result['candidates'][0]['content']['parts']) > 0:
        generated_content = result['candidates'][0]['content']['parts'][0]['text']
        print(generated_content)
    else:
        print("Error: Unexpected response structure from Gemini API.")
        print(f"Full Gemini response: {json.dumps(result, indent=2)}")
        print("Sorry, I couldn't generate a response.")

except requests.exceptions.RequestException as e:
    print(f"Error making request to Gemini API: {e}")
    print("Sorry, I'm having trouble connecting to the AI.")
except json.JSONDecodeError as e:
    print(f"Error decoding JSON response from Gemini API: {e}")
    print(f"Raw response content: {response.text if 'response' in locals() else 'No raw response available'}")
    print("Sorry, I received an unreadable response from the AI.")