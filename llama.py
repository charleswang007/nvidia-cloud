
import requests, base64
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

invoke_url = "https://integrate.api.nvidia.com/v1/chat/completions"
stream = False

# Get user question
user_question = input("Enter your question: ")

# Get API key from environment variable
api_key = os.getenv('NVIDIA_API_KEY')
if not api_key:
    print("Error: NVIDIA_API_KEY not found in .env file")
    exit(1)

headers = {
  "Authorization": f"Bearer {api_key}",
  "Accept": "text/event-stream" if stream else "application/json"
}

payload = {
  "model": "meta/llama-4-maverick-17b-128e-instruct",
  "messages": [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": user_question}
  ],
  "max_tokens": 512,
  "temperature": 1.00,
  "top_p": 1.00,
  "frequency_penalty": 0.00,
  "presence_penalty": 0.00,
  "stream": stream
}

response = requests.post(invoke_url, headers=headers, json=payload)

if stream:
    for line in response.iter_lines():
        if line:
            print(line.decode("utf-8"))
else:
    # Extract just the AI's answer from the response
    response_data = response.json()
    if 'choices' in response_data and len(response_data['choices']) > 0:
        ai_answer = response_data['choices'][0]['message']['content']
        print("AI:", ai_answer)
    else:
        print("Error: No valid response received")
