import customtkinter as ctk

class PAL_9000(ctk.CTk): 
    #Class Attributes
    Width = 800
    Height = 500

    def __init__(self):
        super().__init__()
        self.title("PAL_9000")
        self.center_window(self.Width, self.Height, self._get_window_scaling())

    def center_window(self: ctk, Width: int, Height: int, scale_factor: float = 1.0):    #A funciton in a class is called a method
        self.update_idletasks()
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        #print(screen_width,screen_height)
        x_pos = int(((screen_width/2)-(Width/2))*scale_factor)
        y_pos = int(((screen_height/2)-(Height/2))*scale_factor)
        #print(x_pos, y_pos)
        self.geometry(f"{Width}x{Height}+{x_pos}+{y_pos}") 

        self.minsize(800, 500)

    def TabView(self):
        Window_Height = self.winfo_height()  
        Sidebar = ctk.CTkFrame(self, width=200, height=Window_Height, fg_color="Blue", border_width=5)
        #All the "Tabs" will be placed here too.

if __name__ == "__main__":
    #center_window(root, Width, Height, root._get_window_scaling())    
    app = PAL_9000()
    app.mainloop()
        
