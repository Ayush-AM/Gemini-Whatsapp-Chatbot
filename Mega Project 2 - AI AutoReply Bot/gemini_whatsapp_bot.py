import pyautogui
import time
import pyperclip
import requests
import json

API_KEY = "AIzaSyBTFWwrM18Irdka_4pcA8Ed7aC2zZQxU-c"
GEMINI_API_URL = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={API_KEY}"

def is_last_message_from_sender(chat_log, sender_name="Ankush Ujawane Dada"):
    messages = chat_log.strip().split("/2024] ")
    if not messages:
        return False
    last_message_entry = messages[-1]
    if sender_name in last_message_entry:
        return True
    return False

def generate_gemini_response(chat_history):
    headers = {
        'Content-Type': 'application/json'
    }
    payload = {
        "contents": [
            {"role": "user", "parts": [{"text": "You are a person named Ayush who speaks naturally in Hindi and English (Hinglish), like a typical Indian friend. You are friendly, gentle, and directly participate in the conversation. Your goal is to respond to the last message in the provided chat history as Ayush. Do NOT refer to yourself as 'Ayush' in your responses unless absolutely necessary for clarity. Just give the text message.)"}]},
            {"role": "user", "parts": [{"text": "Do not start like this [21:02, 12/6/2024] Rohan Das: "}]},
            {"role": "user", "parts": [{"text": chat_history}]}
        ]
    }
    try:
        response = requests.post(GEMINI_API_URL, headers=headers, data=json.dumps(payload))
        response.raise_for_status()
        result = response.json()
        if result.get('candidates') and len(result['candidates']) > 0 and \
           result['candidates'][0].get('content') and \
           result['candidates'][0]['content'].get('parts') and \
           len(result['candidates'][0]['content']['parts']) > 0:
            return result['candidates'][0]['content']['parts'][0]['text']
        else:
            print("Error: Unexpected response structure from Gemini API.")
            print(f"Full Gemini response: {json.dumps(result, indent=2)}")
            return "Sorry, I couldn't generate a response."
    except requests.exceptions.RequestException as e:
        print(f"Error making request to Gemini API: {e}")
        return "Sorry, I'm having trouble connecting to the AI."
    except json.JSONDecodeError as e:
        print(f"Error decoding JSON response from Gemini API: {e}")
        return "Sorry, I received an unreadable response from the AI."

print("Clicking on the chat application icon...")
pyautogui.click(1059, 966)
time.sleep(1)

print("Starting chat monitoring loop...")
while True:
    time.sleep(5)
    print("Selecting chat history...")
    pyautogui.moveTo(756, 235)
    pyautogui.dragTo(1831, 910, duration=2.0, button='left')
    print("Copying selected text...")
    pyautogui.hotkey('ctrl', 'c')
    time.sleep(2)
    pyautogui.click(1863, 875)
    chat_history = pyperclip.paste()
    print("\n--- Copied Chat History ---")
    print(chat_history)
    print("---------------------------\n")
    is_from_target_sender = is_last_message_from_sender(chat_history, sender_name="Ankush Ujawane Dada")
    print(f"Is last message from 'Ankush Ujawane Dada'? {is_from_target_sender}")
    if is_from_target_sender:
        print("Last message is from target sender. Generating response...")
        response_text = generate_gemini_response(chat_history)
        print(f"Generated Response: {response_text}")
        pyperclip.copy(response_text)
        print("Clicking on message input box...")
        pyautogui.click(1100, 954)
        time.sleep(1)
        print("Pasting response...")
        pyautogui.hotkey('ctrl', 'v')
        time.sleep(1)
        print("Pressing Enter to send...")
        pyautogui.press('enter')
        print("Response sent!")
    else:
        print("Last message not from target sender. No action taken.")