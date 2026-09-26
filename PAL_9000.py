import customtkinter as ctk
from PIL import Image, ImageTk

# Configuring window once @ beginning
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class PAL_9000(ctk.CTk): 
    def __init__(self):
        super().__init__()

        # call functions here
        self.configure_window(self._get_window_scaling())

        # create sidebar frame with widgets
        home = ctk.CTkImage(dark_image=Image.open(r"C:\Users\rohrc\Documents\ENGINEERING\Electronics and Software\PAL_9000_Project\PAL_9000_App\home.png"))
        settings = ctk.CTkImage(dark_image=Image.open(r"C:\Users\rohrc\Documents\ENGINEERING\Electronics and Software\PAL_9000_Project\PAL_9000_App\settings.png"))
        database = ctk.CTkImage(dark_image=Image.open(r"C:\Users\rohrc\Documents\ENGINEERING\Electronics and Software\PAL_9000_Project\PAL_9000_App\servers.png"))
        clipboard = ctk.CTkImage(dark_image=Image.open(r"C:\Users\rohrc\Documents\ENGINEERING\Electronics and Software\PAL_9000_Project\PAL_9000_App\clipboard.png"))
        video = ctk.CTkImage(dark_image=Image.open(r"C:\Users\rohrc\Documents\ENGINEERING\Electronics and Software\PAL_9000_Project\PAL_9000_App\cam-recorder.png"))
        antenna = ctk.CTkImage(dark_image=Image.open(r"C:\Users\rohrc\Documents\ENGINEERING\Electronics and Software\PAL_9000_Project\PAL_9000_App\antenna.png"))
        self.Sidebar = ctk.CTkFrame(self)
        self.Sidebar.grid_rowconfigure(6, weight=1)
        self.Sidebar.grid(row=0, column=0, padx=10, pady=(10, 15), sticky="nsw")    # Synonym for packing the Frame (makes it appear) sticky="North, South, West"
    
        #The Menu for the Tabs:
        #Position of Buttuns has to be adjusted!
        self.Sidebar_Rockets = ctk.CTkButton(master=self.Sidebar, text="Rockets", image=home, anchor="w", command= self.Rockets) 
        self.Sidebar_Rockets.grid(row=1, column=0, padx=10, pady=(10, 0), sticky="w")
        self.Sidebar_Checklists = ctk.CTkButton(master=self.Sidebar, text="Checklists", image=clipboard,anchor="w", command= self.Checklists)
        self.Sidebar_Checklists.grid(row=2, column=0, padx=10,pady=(10, 0), sticky="w")
        self.Sidebar_FlightData = ctk.CTkButton(master=self.Sidebar, text="Flight Data", image= database, anchor="w", command= self.Data)
        self.Sidebar_FlightData.grid(row=3, column=0, padx=10, pady=(10, 0), sticky="w")
        self.Sidebar_FlightVideo = ctk.CTkButton(master=self.Sidebar, text="Flight Videos", image= video, anchor="w", command= self.Video)
        self.Sidebar_FlightVideo.grid(row=4, column=0, padx=10,pady=(10, 0), sticky="w")
        self.Sidebar_Tlm = ctk.CTkButton(master=self.Sidebar, text="Telemetry", image= antenna ,anchor="w", command= self.Tlm)
        self.Sidebar_Tlm.grid(row=6, column=0, padx=10, pady=(10,0), sticky="w")
        self.Sidebar_Settings = ctk.CTkButton(master=self.Sidebar, text="Settings", image=settings, anchor = "w", command= self.Settings)
        self.Sidebar_Settings.grid(row=7, column=0, padx=10, pady=(10,10), sticky="s")

        

    def configure_window(self: ctk, scale_factor: float = 1.0):    #A funciton in a class is called a method
        self.update_idletasks()

        # configure grid layout
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # configure screen position and height/ width
        Width = 800
        Height = 500
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        #print(screen_width,screen_height)
        x_pos = int(((screen_width/2)-(Width/2))*scale_factor)
        y_pos = int(((screen_height/2)-(Height/2))*scale_factor)
        #print(x_pos, y_pos)
        self.geometry(f"{Width}x{Height}+{x_pos}+{y_pos}") 
        self.title("PAL_9000")
        self.minsize(800, 500)

    def Rockets(self):
        pass

    def Checklists(self):
        pass

    def Data(self):
        pass

    def Video(self):
        pass

    def Tlm(self):
        pass

    def Settings(self):
        pass

if __name__ == "__main__":
    #center_window(root, Width, Height, root._get_window_scaling())    
    app = PAL_9000()
    app.mainloop()
        
