import tkinter as tk

class AreaSelector:
    def __init__(self):
        self.root = tk.Tk()
        
        self.root.overrideredirect(True)
        self.root.attributes("-topmost", True)
        
        self.screen_width = self.root.winfo_screenwidth()
        self.screen_height = self.root.winfo_screenheight()
        self.root.geometry(f"{self.screen_width}x{self.screen_height}+0+0")
        
        self.root.attributes("-alpha", 0.3)
        self.root.configure(cursor="cross")

        self.canvas = tk.Canvas(self.root, cursor="cross", bg="gray")
        self.canvas.pack(fill="both", expand=True)

        self.canvas.bind("<Button-1>", self.on_button_press)
        self.canvas.bind("<B1-Motion>", self.on_move_press)
        self.canvas.bind("<ButtonRelease-1>", self.on_button_release)

        self.start_x = None
        self.start_y = None
        self.rect = None
        
        self.selected_box = None

    def on_button_press(self, event):
        self.start_x = event.x
        self.start_y = event.y
        self.rect = self.canvas.create_rectangle(self.start_x, self.start_y, self.start_x, self.start_y, outline="red", width=2)

    def on_move_press(self, event):
        cur_x, cur_y = event.x, event.y
        self.canvas.coords(self.rect, self.start_x, self.start_y, cur_x, cur_y)

    def on_button_release(self, event):
        end_x, end_y = event.x, event.y
        
        x1 = min(self.start_x, end_x)
        y1 = min(self.start_y, end_y)
        x2 = max(self.start_x, end_x)
        y2 = max(self.start_y, end_y)
        
        width = x2 - x1
        height = y2 - y1

        if width > 10 and height > 10:
            self.selected_box = {"x": x1, "y": y1, "width": width, "height": height}
            
        self.root.destroy()

    def run(self):
        self.root.mainloop()
        return self.selected_box

def select_area():
    """この関数を呼び出すと、画面選択UIが起動して座標を返します"""
    selector = AreaSelector()
    return selector.run()

if __name__ == "__main__":
    print("画面をドラッグして範囲を選んでください...")
    box = select_area()
    print("選択された範囲:", box)