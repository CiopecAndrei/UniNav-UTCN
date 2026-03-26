import tkinter as tk
from chatbot.nlp_engine import process_input
from chatbot.intent_classifier import classify_intent
from chatbot.response_generator import generate_response
from gui.chat_window import ChatWindow

class ChatApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("UniNav UTCN Chatbot")
        self.chat_window = ChatWindow(self.root, self.get_chatbot_response)

    def get_chatbot_response(self, user_input):
        if not user_input.strip():
            return "Please type a message."
        
        processed_input = process_input(user_input)
        
        intent_tag, entities = classify_intent(processed_input)
        
        response = generate_response(intent_tag, entities)
        
        return response

    def run(self):
        self.root.mainloop()

if __name__ == '__main__':
    app = ChatApp()
    app.run()