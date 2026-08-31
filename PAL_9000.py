import customtkinter as ctk

#Variables
Width = 800
Height = 500

class App: 
    def __init__(self, root):
        self.root = root
        root.title("PAL_9000")

def center_window(window: ctk, Width: int, Height: int, scale_factor: float = 1.0):
    window.update_idletasks()
    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()
    print(screen_width,screen_height)
    x_pos = int(((screen_width/2)-(Width/2))*scale_factor)
    y_pos = int(((screen_height/2)-(Height/2))*scale_factor)
    print(x_pos, y_pos)
    window.geometry(f"{Width}x{Height}+{x_pos}+{y_pos}") 

    window.minsize(800, 500)

root = ctk.CTk()
center_window(root, Width, Height, root._get_window_scaling())
PAL_9000 = App(root)
root.mainloop()
        
