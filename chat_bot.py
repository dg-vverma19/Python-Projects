# import gemini ai and os for console clearing 
import google.generativeai as genai 
import os

def load_env_file():
    env_path = os.path.join(os.path.dirname(__file__), '.env')
    try:
        with open(env_path, encoding='utf-8') as env_file:
            for line in env_file:
                line = line.strip()
                if not line or line.startswith('#') or '=' not in line:
                    continue
                key, value = line.split('=', 1)
                os.environ.setdefault(key.strip(), value.strip().strip('"\''))
    except FileNotFoundError:
        pass

load_env_file()  # Load environment variables from .env file

# import markdown

# finds operating system and clears console on python 
def clear_console():
    os.system('cls' if os.name == 'nt' else 'clear')

# function to allow user to interact with ai 
def get_response(input): 
    response = chat.send_message(input)
    # mark_down = markdown.markdown(response.text)
    print(response.text) # print actual text not code with .text\

# function to get system instruction from user
def system_instruction():
    print("Welcome to the custom chatbot! 🤖")
    print("***********************************")

    print("Would you like your AI to mimic something, or have a specific instruction to it? Type 'no' if you would not! ")
    print("Please input something like, *Talk like __* or *Answer like __* or else it will not work! ", end = "")
    print("Make sure it actually makes sense! ", end = "")
    user_instruction = input()

    if (user_instruction.lower() != 'no'):
        return user_instruction
    else:
        return -1
    
# confirm API key and select Gemini Model
clear_console() 
genai.configure(api_key = os.getenv('API_KEY'))
model = genai.GenerativeModel('gemini-1.5-flash')

chat = model.start_chat(history=[])
user_instruction = system_instruction()

if (user_instruction == -1):
    clear_console()
else:
    chat.send_message(user_instruction)

# print intro once not multiple times 
clear_console()
if(user_instruction != -1):
    print("I am a chatbot! I will " + user_instruction.lower() + "!" + " Type anything to begin, or type *stop* to end the program! ", end=" ")
else:
    print("I am a chatbot! Type anything to begin, or type *stop* to end the program! ", end=" ")

# infinite loop to continue chat history
while (True):
    # create chat, with bullet points
    print('> ', end = "")     
    userInput = input()

    if userInput == "stop":
        clear_console()
        print("Goodbye! ")
        break

    clear_console()
    get_response(userInput)