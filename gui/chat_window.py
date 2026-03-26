import tkinter as tk
from tkinter import scrolledtext
import re
from PIL import Image, ImageTk
from gui.styles import configure_styles

class ChatWindow:
    def __init__(self, master, callback_function):
        self.master = master
        self.callback = callback_function
        
        self.master.geometry('500x700')
        self.master.title("UniNav UTCN")
        self.master.configure(bg='#F8F9FA')

        self.bot_icon = self.load_icon("assets/icons/bot-logo.png", (30, 30))
        self.user_icon = self.load_icon("assets/icons/user.png", (30, 30))
        
        self.input_frame = tk.Frame(master, pady=15, bg='#F8F9FA')
        self.input_frame.pack(side=tk.BOTTOM, fill=tk.X, padx=20)
        
        self.user_input = tk.Entry(self.input_frame, font=('Segoe UI', 10), relief=tk.FLAT, 
                                   highlightbackground="#E0E0E0", highlightthickness=1)
        self.user_input.pack(side=tk.LEFT, fill=tk.X, expand=True, ipadx=10, ipady=10)
        self.user_input.bind("<Return>", lambda event: self.send_message())
        
        self.send_button = tk.Button(self.input_frame, text="Send", command=self.send_message, 
                                     bg='#C10002', fg='white', font=('Segoe UI', 10, 'bold'), 
                                     relief=tk.FLAT, padx=20, cursor="hand2")
        self.send_button.pack(side=tk.RIGHT, padx=(10, 0))

        self.chat_history = scrolledtext.ScrolledText(master, wrap=tk.WORD, state='disabled')
        self.chat_history.pack(side=tk.TOP, fill=tk.BOTH, expand=True)
        
        configure_styles(self.chat_history)

        self.image_references = [] 
        
        self.display_message("Hi! I am UniNav-UTCN. Ask me about classrooms on campus and I will help you find them! :).", "UniNav")
        self.user_input.focus_set()

    def load_icon(self, path, size):
        try:
            img = Image.open(path)
            img = img.resize(size, Image.Resampling.LANCZOS)
            return ImageTk.PhotoImage(img)
        except: return None

    def display_message(self, message, sender):
        self.chat_history.config(state='normal')
        
        is_user = sender.lower() == 'user'
        # Professional Colors
        user_bubble_bg = '#C10002' # UTCN Blue
        bot_bubble_bg = '#FFFFFF'  # White for bot
        bot_border_color = '#E0E0E0'
        
        # 1. Row Container
        row_frame = tk.Frame(self.chat_history, bg='#F8F9FA')
        
        # 2. Icon and Bubble Layout
        icon = self.user_icon if is_user else self.bot_icon
        
        # Create the Bubble Frame
        bubble_container = tk.Frame(
            row_frame, 
            bg=user_bubble_bg if is_user else bot_bubble_bg,
            highlightbackground=bot_border_color if not is_user else user_bubble_bg,
            highlightthickness=1,
            padx=12, pady=8
        )
        
        # Message Content Label
        text_content = re.sub(r'\[IMAGE_PATH:(.*?)\]', '', message).strip()
        msg_label = tk.Label(
            bubble_container, 
            text=text_content, 
            font=('Segoe UI', 10), 
            bg=user_bubble_bg if is_user else bot_bubble_bg, 
            fg='#FFFFFF' if is_user else '#212529', 
            wraplength=280,
            justify=tk.LEFT
        )
        msg_label.pack()

        # Logic to pack Icon and Bubble side-by-side without Name tags
        if is_user:
            # User: Bubble then Icon on the right
            bubble_container.pack(side=tk.RIGHT, padx=(0, 5), pady=5)
            if icon:
                tk.Label(row_frame, image=icon, bg='#F8F9FA').pack(side=tk.RIGHT, anchor=tk.S)
        else:
            # Bot: Icon then Bubble on the left
            if icon:
                tk.Label(row_frame, image=icon, bg='#F8F9FA').pack(side=tk.LEFT, padx=(0, 5), anchor=tk.S)
            bubble_container.pack(side=tk.LEFT, pady=5)

        # 3. Insert Row into History with Alignment
        self.chat_history.window_create(tk.END, window=row_frame)
        
        # Apply the justification tag to the current line
        line_idx = self.chat_history.index("end-2c linestart")
        self.chat_history.tag_add('right_align' if is_user else 'left_align', line_idx, f"{line_idx} lineend")
        
        self.chat_history.insert(tk.END, '\n')

        # 4. Handle Classroom Images
        img_match = re.search(r'\[IMAGE_PATH:(.*?)\]', message)
        if img_match:
            self.display_embedded_image(img_match.group(1))

        self.chat_history.config(state='disabled')
        self.chat_history.see(tk.END)

    def display_embedded_image(self, path):
        try:
            img = Image.open(path)
            max_w = 300
            ratio = max_w / float(img.width)
            img = img.resize((max_w, int(img.height * ratio)), Image.Resampling.LANCZOS)
            tk_img = ImageTk.PhotoImage(img)
            self.image_references.append(tk_img)
            
            img_label = tk.Label(self.chat_history, image=tk_img, bg='#F8F9FA', pady=10)
            self.chat_history.window_create(tk.END, window=img_label)
            self.chat_history.insert(tk.END, '\n')
        except: pass

    def send_message(self):
        text = self.user_input.get().strip()
        if text:
            self.display_message(text, "user")
            self.user_input.delete(0, tk.END)
            response = self.callback(text)
            self.display_message(response, "UniNav")