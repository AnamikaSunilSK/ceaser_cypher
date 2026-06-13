
import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox

class CaesarCipherGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Caesar Cipher - Encryption Tool")
        self.root.geometry("700x600")
        self.root.configure(bg='#1e1e1e')
        
        self.colors = {
            'bg': '#1e1e1e',
            'fg': '#d4d4d4',
            'accent': '#007acc',
            'success': '#4ec9b0'
        }
        
        self.setup_ui()
        
    def setup_ui(self):
      
        title = tk.Label(self.root, text="🔐 Caesar Cipher Tool", 
                        font=("Arial", 18, "bold"),
                        bg=self.colors['bg'], fg=self.colors['accent'])
        title.pack(pady=10)
  
        main_frame = tk.Frame(self.root, bg=self.colors['bg'])
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
       
        tk.Label(main_frame, text="Input Text:", 
                bg=self.colors['bg'], fg=self.colors['fg']).pack(anchor=tk.W)
        self.input_text = scrolledtext.ScrolledText(main_frame, height=5,
                                                     bg='#2d2d2d', fg=self.colors['fg'])
        self.input_text.pack(fill=tk.X, pady=5)
     
        shift_frame = tk.Frame(main_frame, bg=self.colors['bg'])
        shift_frame.pack(fill=tk.X, pady=10)
        
        tk.Label(shift_frame, text="Shift Amount (1-25):", 
                bg=self.colors['bg'], fg=self.colors['fg']).pack(side=tk.LEFT)
        self.shift_var = tk.IntVar(value=3)
        self.shift_spinbox = tk.Spinbox(shift_frame, from_=1, to=25, 
                                        textvariable=self.shift_var,
                                        width=5, bg='#2d2d2d', fg=self.colors['fg'])
        self.shift_spinbox.pack(side=tk.LEFT, padx=10)
      
        button_frame = tk.Frame(main_frame, bg=self.colors['bg'])
        button_frame.pack(fill=tk.X, pady=10)
        
        tk.Button(button_frame, text="🔒 Encrypt", command=self.encrypt,
                 bg=self.colors['accent'], fg='white', padx=20).pack(side=tk.LEFT, padx=5)
        tk.Button(button_frame, text="🔓 Decrypt", command=self.decrypt,
                 bg='#3c3c3c', fg=self.colors['fg'], padx=20).pack(side=tk.LEFT, padx=5)
        tk.Button(button_frame, text="📋 Clear", command=self.clear,
                 bg='#3c3c3c', fg=self.colors['fg'], padx=20).pack(side=tk.LEFT, padx=5)
  
        tk.Label(main_frame, text="Result:", 
                bg=self.colors['bg'], fg=self.colors['fg']).pack(anchor=tk.W)
        self.result_text = scrolledtext.ScrolledText(main_frame, height=5,
                                                     bg='#2d2d2d', fg=self.colors['success'])
        self.result_text.pack(fill=tk.X, pady=5)
      
        info_frame = tk.Frame(main_frame, bg=self.colors['bg'], relief=tk.GROOVE, bd=1)
        info_frame.pack(fill=tk.X, pady=10)
        
        info_text = """📖 How it works:
• Each letter is shifted by the specified amount
• Example: Shift 3 → 'A' becomes 'D', 'B' becomes 'E'
• Preserves case and non-letters remain unchanged
• Decryption shifts in opposite direction"""
        
        tk.Label(info_frame, text=info_text, justify=tk.LEFT,
                bg=self.colors['bg'], fg=self.colors['fg'],
                font=("Arial", 9)).pack(pady=5, padx=5)
        
    def caesar_cipher(self, text, shift, mode='encrypt'):
        """Apply Caesar cipher transformation"""
        result = []
        if mode == 'decrypt':
            shift = -shift
            
        for char in text:
            if char.isupper():
                shifted = chr((ord(char) - 65 + shift) % 26 + 65)
                result.append(shifted)
            elif char.islower():
                shifted = chr((ord(char) - 97 + shift) % 26 + 97)
                result.append(shifted)
            else:
                result.append(char)
        
        return ''.join(result)
    
    def encrypt(self):
        text = self.input_text.get(1.0, tk.END).rstrip('\n')
        if not text:
            messagebox.showwarning("Empty", "Please enter text to encrypt")
            return
        
        shift = self.shift_var.get()
        encrypted = self.caesar_cipher(text, shift, 'encrypt')
        self.result_text.delete(1.0, tk.END)
        self.result_text.insert(1.0, encrypted)
        
    def decrypt(self):
        text = self.input_text.get(1.0, tk.END).rstrip('\n')
        if not text:
            messagebox.showwarning("Empty", "Please enter text to decrypt")
            return
        
        shift = self.shift_var.get()
        decrypted = self.caesar_cipher(text, shift, 'decrypt')
        self.result_text.delete(1.0, tk.END)
        self.result_text.insert(1.0, decrypted)
        
    def clear(self):
        self.input_text.delete(1.0, tk.END)
        self.result_text.delete(1.0, tk.END)

if __name__ == "__main__":
    root = tk.Tk()
    app = CaesarCipherGUI(root)
    root.mainloop()
