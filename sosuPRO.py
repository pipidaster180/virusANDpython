import tkinter as tk
import random

PHRASES = [
    "лох",
    "ты похож на дебила"
]

COLORS = ["#FF0000"]

class PrankWindow:
    def __init__(self, root):
        self.root = root
        
        self.root.overrideredirect(True)
        
        self.width = 500
        self.height = 150
        
        self.root.attributes('-topmost', True)
        
        self.screen_width = self.root.winfo_screenwidth()
        self.screen_height = self.root.winfo_screenheight()
        self.x = random.randint(0, self.screen_width - self.width)
        self.y = random.randint(0, self.screen_height - self.height)
        
        self.root.geometry(f"{self.width}x{self.height}+{self.x}+{self.y}")
        
        self.dx = random.choice([-15, -12, 12, 15])
        self.dy = random.choice([-15, -12, 12, 15])
        
        self.create_widgets()
        self.move()
        self.start_color_flicker()

    def create_widgets(self):
        bg_color = random.choice(COLORS)
        fg_color = "#FF0000"
        
        self.root.configure(bg=bg_color)
        
        self.label = tk.Label(
            self.root, 
            text=random.choice(PHRASES), 
            font=("Arial", 32, "bold"), 
            bg=bg_color, 
            fg=fg_color
        )
        self.label.pack(expand=True, fill="both")
        
        self.root.protocol("WM_DELETE_WINDOW", self.do_nothing)

    def do_nothing(self):
        pass

    def move(self):
        self.x += self.dx
        self.y += self.dy
        
        if self.x <= 0 or self.x + self.width >= self.screen_width:
            self.dx = -self.dx
            self.change_style()
            
        if self.y <= 0 or self.y + self.height >= self.screen_height:
            self.dy = -self.dy
            self.change_style()
            
        self.root.geometry(f"{self.width}x{self.height}+{self.x}+{self.y}")
        
        self.root.after(5, self.move)

    def change_style(self):
        bg_color = random.choice(COLORS)
        fg_color = "#FF0000"
        
        self.root.configure(bg=bg_color)
        self.label.configure(bg=bg_color, fg=fg_color, text=random.choice(PHRASES))

    def start_color_flicker(self):
        self.change_style()
        self.root.after(1000, self.start_color_flicker)


def create_new_window():
    global root
    new_root = tk.Tk()
    
    new_root.attributes('-topmost', True)
    
    app = PrankWindow(new_root)
    root.after(4000, create_new_window)


if __name__ == "__main__":
    root = tk.Tk()
    
    root.attributes('-topmost', True)
    
    app = PrankWindow(root)
    
    root.after(4000, create_new_window)
    root.mainloop()
