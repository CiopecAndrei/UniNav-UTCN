import tkinter as tk

def configure_styles(chat_history_widget):
    utcn_blue = "#C10002"  
    bg_color = "#F8F9FA"   
    
    chat_history_widget.config(
        font=('Segoe UI', 10),
        bg=bg_color,
        relief=tk.FLAT,
        padx=20,
        pady=20,
        spacing1=12,  
        spacing3=12,
        cursor="arrow"
    )

    # Alignment Tags for the Row Frames
    chat_history_widget.tag_config('right_align', justify='right')
    chat_history_widget.tag_config('left_align', justify='left')
    
    # Text styles used inside labels
    chat_history_widget.tag_config('data_highlight', font=('Segoe UI', 10, 'bold'))
    