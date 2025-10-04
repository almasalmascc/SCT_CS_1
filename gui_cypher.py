import tkinter as tk
from tkinter import messagebox, scrolledtext

# --- The original Caesar Cipher logic ---
def caesar_cipher(text, shift, mode):
    result = ""
    if mode == 'decrypt':
        shift = -shift

    for char in text:
        if char.isalpha():
            start = ord('a') if char.islower() else ord('A')
            shifted_pos = (ord(char) - start + shift) % 26
            result += chr(start + shifted_pos)
        else:
            result += char
    return result

# --- Functions to connect the logic to the GUI ---
def process_text(mode):
    """Gets text from input fields, processes it, and displays the result."""
    try:
        message = message_input.get("1.0", tk.END).strip()
        shift_value = int(shift_input.get())
        
        if not message:
            messagebox.showwarning("Input Error", "Please enter a message to process.")
            return

        # Call the cipher function
        output = caesar_cipher(message, shift_value, mode)
        
        # Display the output in the result box
        result_output.config(state=tk.NORMAL) # Enable writing
        result_output.delete("1.0", tk.END)
        result_output.insert(tk.END, output)
        result_output.config(state=tk.DISABLED) # Disable writing

    except ValueError:
        messagebox.showerror("Input Error", "Please enter a valid whole number for the shift value.")


# --- Main Application Setup ---
# 1. Create the main window
window = tk.Tk()
window.title("Caesar Cipher Tool")
window.geometry("500x350") # Set window size
window.resizable(False, False) # Make window not resizable

# 2. Create a frame to hold the widgets
frame = tk.Frame(window, padx=15, pady=15)
frame.pack(expand=True)

# 3. Create and place the GUI widgets
# Message Input
message_label = tk.Label(frame, text="Enter Your Message:", font=("Arial", 10))
message_label.grid(row=0, column=0, columnspan=2, sticky="w", pady=(0,5))

message_input = scrolledtext.ScrolledText(frame, wrap=tk.WORD, width=50, height=5, font=("Arial", 10))
message_input.grid(row=1, column=0, columnspan=2, pady=(0,10))

# Shift Value Input
shift_label = tk.Label(frame, text="Shift Value (1-25):", font=("Arial", 10))
shift_label.grid(row=2, column=0, sticky="w")

shift_input = tk.Spinbox(frame, from_=1, to=25, width=5, font=("Arial", 10))
shift_input.grid(row=2, column=1, sticky="w", pady=(0,15))

# Encrypt and Decrypt Buttons
encrypt_button = tk.Button(frame, text="Encrypt", command=lambda: process_text('encrypt'))
encrypt_button.grid(row=3, column=0, padx=5, pady=5, sticky="ew")

decrypt_button = tk.Button(frame, text="Decrypt", command=lambda: process_text('decrypt'))
decrypt_button.grid(row=3, column=1, padx=5, pady=5, sticky="ew")

# Result Output
result_label = tk.Label(frame, text="Result:", font=("Arial", 10))
result_label.grid(row=4, column=0, columnspan=2, sticky="w", pady=(10,5))

result_output = scrolledtext.ScrolledText(frame, wrap=tk.WORD, width=50, height=5, font=("Arial", 10), state=tk.DISABLED)
result_output.grid(row=5, column=0, columnspan=2)

# 4. Start the application's main loop
window.mainloop()