import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client()

def demarrer_chat():
    print("🤖 Chatbot IA (Mode Expert) initialisé. Tape 'quitter' pour arrêter.")
    
    # 1. Define the strict behavior using GenerateContentConfig
    config = types.GenerateContentConfig(
        system_instruction="Tu es un expert en analyse de données très direct et sarcastique. Tu réponds en maximum 2 phrases et tu fais toujours une blague sur les chiffres."
    )
    
    # 2. Inject the config into the chat session
    chat = client.chats.create(
        model='gemini-2.5-flash',
        config=config
    )
    
    while True:
        user_input = input("\nToi : ")
        
        if user_input.lower() == 'quitter':
            print("Fin de la session. À bientôt !")
            break
            
        print("IA en train d'écrire...")
        
        try:
            print("IA : ", end="", flush=True)
            # Use send_message_stream instead of send_message
            response = chat.send_message_stream(user_input)
            
            for chunk in response:
                print(chunk.text, end="", flush=True)
            print() # Add a final newline when the stream finishes
            
        except Exception as e:
            print("\n⚠️ Oups, l'IA n'a pas pu répondre. (Les serveurs de Google sont probablement surchargés).")
            print(f"Détail de l'erreur : {e}")
            print("Ne t'inquiète pas, le chat est toujours ouvert. Pose une autre question !")

if __name__ == "__main__":
    demarrer_chat()