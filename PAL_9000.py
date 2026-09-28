import customtkinter as ctk
from PIL import Image
from Translations import TRANSLATIONS

# Configuring window once @ beginning
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

Version = "V 1.0.0"
Release_Date = "27.09.2026"
Language = "English"
Scale = "100%"
GitHub = "www.NikolasRohriscool.com"


class Settings_Window(ctk.CTkToplevel):
    def __init__(self, parent):
        super().__init__(parent)

        translation = TRANSLATIONS[Language]

        self.parent = parent
        self.title("Settings")
        self.geometry("400x570")
        self.resizable(False,False)

        self.grid_columnconfigure((0,1), weight=1)
        self.grid_rowconfigure((0,1,2,3,4,5,6,7,8,9,10), weight=0)

        Logo = ctk.CTkImage(light_image=Image.open(r"C:\Users\rohrc\Documents\ENGINEERING\Electronics and Software\PAL_9000_Project\PAL_9000_App\Logo White.jpg"),
                                 dark_image=Image.open(r"C:\Users\rohrc\Documents\ENGINEERING\Electronics and Software\PAL_9000_Project\PAL_9000_App\Logo Dark.jpg"), size=(180, 180))

        self.Settings_Logo = ctk.CTkLabel(self, image=Logo, text="")
        self.Settings_Logo.grid(row=0, column=0, rowspan=3, padx=(10,10), pady=(30,30))
        self.Information = ctk.CTkLabel(self, text="PAL 9000", font=("Nulshock", 24))
        self.Information.grid(row=0, column= 1, pady=(30,10), padx=(10,30))
        self.Information1 = ctk.CTkLabel(self, text=Version, font=("Nulshock", 18))
        self.Information1.grid(row=1, column=1, padx=(10,30), pady=(0,10))
        self.Information2 = ctk.CTkLabel(self, text=f"{translation["Dev"]} \n Nikolas Rohr \n {Release_Date}", font=("Nulshock", 14))
        self.Information2.grid(row=2, column=1, padx=(10,30), pady=(10,10))
        # Horizontal divider
        self.Divider = ctk.CTkFrame(self, height=2, fg_color="gray")
        self.Divider.grid( column=0, row=4, columnspan=2, pady=(20,20), padx=(20,20), sticky="ew")
        self.LanguageLabel = ctk.CTkLabel(self, text=f"{translation["Lang"]}", font=("Sans-Serif", 15))
        self.LanguageLabel.grid(row=5, column=0, padx=(15,10), pady=(10,0))
        self.Language_select = ctk.CTkOptionMenu(self, values=["English", "Español", "Deutsch", "Français"], command= self.change_language)
        self.Language_select.set(Language)
        self.Language_select.grid(row=5, column=1, padx=(10,15), pady=(10,0))
        self.Appearance = ctk.CTkLabel(self, text= f"{translation["Theme"]}", font=("Sans-Serif", 15))
        self.Appearance.grid(row=6, column=0, padx=(15,10), pady=(10,0))
        self.Appearance_select = ctk.CTkOptionMenu(self, values=["Light", "Dark", "System"], command=self.change_appearance)
        self.Appearance_select.grid(row=6, column=1, padx=(10,15), pady=(10,0))
        self.Scaling = ctk.CTkLabel(self, text=f"{translation["Scal"]}", font=("Sans-Serif", 15))
        self.Scaling.grid(row=7, column=0, padx=(15,10), pady=(10,0))
        self.Scaling_select = ctk.CTkOptionMenu(self, values=["80%", "90%", "100%", "110%", "120%"], command=self.change_scaling)
        self.Scaling_select.set(Scale)
        self.Scaling_select.grid(row=7, column=1, padx=(10,15), pady=(10,0))
        self.Information3 = ctk.CTkLabel(self, text=f"{translation["Help"]} \n {GitHub}", font=("Sans-Serif", 15))
        self.Information3.grid(row=8, column= 0, columnspan=2, pady=(35,0), padx=(15,15))
        # Horizontal divider2
        self.Divider1 = ctk.CTkFrame(self, height=2, fg_color="gray")
        self.Divider1.grid(column=0, row=9, columnspan=2, pady=(20,20), padx=(20,20), sticky = "ew")
        self.Rst = ctk.CTkButton(self, text="Reset to Default", font=("Sans-Serif", 15), command= self.Reset)
        self.Rst.grid(row=10, column=0, padx=(20,10), pady=(0,20), sticky = "w")
        self.Accept = ctk.CTkButton(self, text="Okay", font=("Sans-Serif", 15), command= self.destroy)
        self.Accept.grid(row=10, column= 1, pady=(0,20), padx=(10,20), sticky = "e")

    def change_language(self, new_language: str):
        global Language
        Language = new_language
        translation = TRANSLATIONS[Language]

        self.Information2.configure(text= f"{translation["Dev"]} \n Nikolas Rohr \n {Release_Date}")
        self.LanguageLabel.configure(text= translation["Lang"])
        self.Appearance.configure(text= translation["Theme"])
        self.Scaling.configure(text= translation["Scal"])
        self.Information3.configure(text=f"{translation["Help"]} \n {GitHub}")
        #Parent widgets
        self.parent.EntryLabel.configure(text=f"{translation["Welc"]} PAL 9000 \n {Version}")
        self.parent.Sidebar_Rockets.configure(text=f"{translation["B1"]}")
        self.parent.Sidebar_Checklists.configure(text=f"{translation["B2"]}")
        self.parent.Sidebar_FlightData.configure(text=f"{translation["B3"]}")
        self.parent.Sidebar_FlightVideo.configure(text=f"{translation["B4"]}")
        self.parent.Sidebar_Tlm.configure(text=f"{translation["B5"]}")
        self.parent.Sidebar_Settings.configure(text=f"{translation["B6"]}")

    def change_appearance(self, new_appearance: str):
        ctk.set_appearance_mode(new_appearance)

    def change_scaling(self, new_scaling: str):
        new_scaling_float = int(new_scaling.replace("%", "")) / 100
        ctk.set_widget_scaling(new_scaling_float)
        global Scale
        Scale = new_scaling

    def Reset(self):
        global Language
        ctk.set_widget_scaling(1)
        ctk.set_appearance_mode("Dark")
        Language = "English"
        translation = TRANSLATIONS[Language]
        self.Information2.configure(text= f"{translation["Dev"]} \n Nikolas Rohr \n {Release_Date}")
        self.LanguageLabel.configure(text= translation["Lang"])
        self.Appearance.configure(text= translation["Theme"])
        self.Scaling.configure(text= translation["Scal"])
        self.Information3.configure(text=f"{translation["Help"]} \n {GitHub}")
        self.parent.EntryLabel.configure(text=f"{translation["Welc"]} PAL 9000 \n {Version}")
        self.parent.Sidebar_Rockets.configure(text=f"{translation["B1"]}")
        self.parent.Sidebar_Checklists.configure(text=f"{translation["B2"]}")
        self.parent.Sidebar_FlightData.configure(text=f"{translation["B3"]}")
        self.parent.Sidebar_FlightVideo.configure(text=f"{translation["B4"]}")
        self.parent.Sidebar_Tlm.configure(text=f"{translation["B5"]}")
        self.parent.Sidebar_Settings.configure(text=f"{translation["B6"]}")

        #ALWAYS COPY THE WHOLE <change_language> WORDLIST INTO HERE, SO THAT IT ALL RESETS, WHEN THE BUTTON IS PRESSED!!!

class PAL_9000(ctk.CTk): 
    def __init__(self):
        super().__init__()

        translation = TRANSLATIONS[Language]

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
        self.Sidebar.grid(row=0, column=0, rowspan=4, padx=10, pady=(10, 15), sticky="ns")    # Synonym for packing the Frame (makes it appear) sticky="North, South"
    
        #The Menu for the Tabs:
        self.Sidebar_Rockets = ctk.CTkButton(master=self.Sidebar, text=f"{translation["B1"]}", font=("Sans-Serif", 15),image=home, anchor="w", command= self.Rockets) 
        self.Sidebar_Rockets.grid(row=1, column=0, padx=10, pady=(10, 0), sticky="we")
        self.Sidebar_Checklists = ctk.CTkButton(master=self.Sidebar, text=f"{translation["B2"]}", font=("Sans-Serif", 15) ,image=clipboard,anchor="w", command= self.Checklists)
        self.Sidebar_Checklists.grid(row=2, column=0, padx=10,pady=(10, 0), sticky="we")
        self.Sidebar_FlightData = ctk.CTkButton(master=self.Sidebar, text=f"{translation["B3"]}", font=("Sans-Serif", 15), image= database, anchor="w", command= self.Data)
        self.Sidebar_FlightData.grid(row=3, column=0, padx=10, pady=(10, 0), sticky="we")
        self.Sidebar_FlightVideo = ctk.CTkButton(master=self.Sidebar, text=f"{translation["B4"]}", font=("Sans-Serif", 15) ,image= video, anchor="w", command= self.Video)
        self.Sidebar_FlightVideo.grid(row=4, column=0, padx=10,pady=(10, 0), sticky="we")
        self.Sidebar_Tlm = ctk.CTkButton(master=self.Sidebar, text=f"{translation["B5"]}", font=("Sans-Serif", 15), image= antenna ,anchor="w", command= self.Tlm)
        self.Sidebar_Tlm.grid(row=6, column=0, padx=10, pady=(10,0), sticky="we")
        self.Sidebar_Settings = ctk.CTkButton(master=self.Sidebar, text=f"{translation["B6"]}", font=("Sans-Serif", 15) ,image=settings, anchor = "w", command= self.Settings)
        self.Sidebar_Settings.grid(row=7, column=0, padx=10, pady=(10,10), sticky="swe")

    def configure_window(self: ctk, scale_factor: float = 1.0):    #A funciton in a class is called a method
        self.update_idletasks()
        self.settings_window = None
        translation = TRANSLATIONS[Language]

        # configure grid layout: Main window and Sidebar
        self.grid_columnconfigure(0, weight=0)
        self.grid_columnconfigure(1, weight=1)
        self.rowconfigure(0, weight=1)  #Buffer
        self.rowconfigure(1, weight=0)
        self.rowconfigure(2, weight=0)
        self.rowconfigure(3, weight=1)  #Buffer
        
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
        #Goated solution here, thanks IAminos
        #self.after(201, lambda: self.iconbitmap(r"C:\Users\rohrc\Documents\ENGINEERING\Electronics and Software\PAL_9000_Project\PAL_9000_App\Icon.ico"))
        self.title("PAL 9000")
        self.minsize(800, 500)

        # Enter message
        Logo = ctk.CTkImage(light_image=Image.open(r"C:\Users\rohrc\Documents\ENGINEERING\Electronics and Software\PAL_9000_Project\PAL_9000_App\Logo White.jpg"),
                                 dark_image=Image.open(r"C:\Users\rohrc\Documents\ENGINEERING\Electronics and Software\PAL_9000_Project\PAL_9000_App\Logo Dark.jpg"), size=(250, 250))
        self.EntryLogo = ctk.CTkLabel(self, image=Logo, text= "")
        self.EntryLogo.grid(row=1, column=1, pady=(10,10), padx=(10,10))
        self.EntryLabel = ctk.CTkLabel(self, text=f"{translation["Welc"]} PAL 9000 \n {Version}", text_color="grey", font=("Nulshock", 24))
        self.EntryLabel.grid(row=2, column=1, pady=(10,20), padx=(10,10))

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
        if self.settings_window is None or not self.settings_window.winfo_exists():
            self.settings_window = Settings_Window(self)
            self.settings_window.lift()

        else:
            self.settings_window.deiconify()   # Make it to a window, not only an icon on the Task bar
            self.settings_window.state("normal")
            self.settings_window.lift()

if __name__ == "__main__":
    #center_window(root, Width, Height, root._get_window_scaling())    
    app = PAL_9000()
    app.mainloop()
        
