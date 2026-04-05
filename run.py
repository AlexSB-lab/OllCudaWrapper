# Python 3.14
import os
os.environ["OLLAMA_DEVICE"] = "cuda"
from ollama import chat, ChatResponse

def main():
    model_name = 'gemma4:26b' 
    while True:
        #print(f'Model uses {os.environ.get("OLLAMA_DEVICE")}')
        user_input = input("> ")
        if user_input.lower() in ['exit', 'quit']:
            break
        response: ChatResponse = chat(
            model=model_name,
            messages=[{'role': 'user', 'content': user_input}],
        )
        print(response['message']['content'])

# MAIN FUNCTION
if __name__ == "__main__":
    main()