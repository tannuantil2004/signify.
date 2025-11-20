import customtkinter as ctk

# --- Practice Page ---

class PracticePage(ctk.CTkFrame):
    """
    Page for interactive sign language practice (e.g., video recognition).
    """
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure((1, 2), weight=1)

        ctk.CTkLabel(self, text="Practice Your ISL Signs", font=ctk.CTkFont(size=24, weight="bold")).grid(row=0, column=0, padx=20, pady=20, sticky="w")
        
        # Placeholder for video feed or camera
        video_frame = ctk.CTkFrame(self, fg_color=("gray90", "gray15"))
        video_frame.grid(row=1, column=0, padx=20, pady=10, sticky="nsew")
        ctk.CTkLabel(video_frame, text="[Webcam/Video Feed Placeholder]", text_color="gray50").pack(expand=True)
        
        # Controls and feedback area
        controls_frame = ctk.CTkFrame(self)
        controls_frame.grid(row=2, column=0, padx=20, pady=10, sticky="ew")
        controls_frame.grid_columnconfigure((0, 1, 2), weight=1)
        
        ctk.CTkLabel(controls_frame, text="Current Word: HELLO", font=ctk.CTkFont(size=20)).grid(row=0, column=0, padx=10, pady=10, sticky="w")
        ctk.CTkButton(controls_frame, text="Next Sign").grid(row=0, column=2, padx=10, pady=10, sticky="e")
        ctk.CTkLabel(controls_frame, text="Feedback: Waiting for sign...", text_color="orange").grid(row=1, column=0, columnspan=3, padx=10, pady=(0, 10), sticky="w")


# --- Dictionary Page ---

class DictionaryPage(ctk.CTkFrame):
    """
    Page for browsing and searching the sign language dictionary.
    """
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        ctk.CTkLabel(self, text="ISL Dictionary", font=ctk.CTkFont(size=24, weight="bold")).grid(row=0, column=0, padx=20, pady=20, sticky="w")
        
        search_frame = ctk.CTkFrame(self, fg_color="transparent")
        search_frame.grid(row=0, column=0, padx=20, pady=(20, 10), sticky="e")
        
        search_entry = ctk.CTkEntry(search_frame, placeholder_text="Search for a sign...", width=300)
        search_entry.pack(side="left", padx=(0, 10))
        ctk.CTkButton(search_frame, text="Search").pack(side="left")

        # Placeholder for the list of signs
        list_frame = ctk.CTkScrollableFrame(self)
        list_frame.grid(row=1, column=0, padx=20, pady=10, sticky="nsew")
        list_frame.grid_columnconfigure(0, weight=1)
        
        # Example list items
        signs = ["A", "B", "C", "D", "E", "F", "G", "Hello", "Thank You", "Good Morning", "Where", "Food"]
        for i, sign in enumerate(signs):
            item_frame = ctk.CTkFrame(list_frame, height=50, corner_radius=5)
            item_frame.grid(row=i, column=0, padx=5, pady=5, sticky="ew")
            item_frame.grid_columnconfigure(0, weight=1)
            ctk.CTkLabel(item_frame, text=sign, font=ctk.CTkFont(size=16)).grid(row=0, column=0, padx=15, sticky="w")
            ctk.CTkButton(item_frame, text="View Sign >", width=100).grid(row=0, column=1, padx=15, pady=5, sticky="e")


# --- Settings Page ---

class SettingsPage(ctk.CTkFrame):
    """
    Page for application configuration and user preferences.
    """
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)
        self.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(self, text="Settings", font=ctk.CTkFont(size=24, weight="bold")).grid(row=0, column=0, padx=20, pady=20, sticky="w")
        
        # Appearance section
        ctk.CTkLabel(self, text="Appearance", font=ctk.CTkFont(size=18, weight="bold")).grid(row=1, column=0, padx=20, pady=(10, 5), sticky="w")
        
        theme_label = ctk.CTkLabel(self, text="App Theme:")
        theme_label.grid(row=2, column=0, padx=(20, 5), pady=5, sticky="w")
        
        self.theme_option = ctk.CTkOptionMenu(self, values=["System", "Dark", "Light"], command=self.change_appearance_mode_event)
        self.theme_option.set(ctk.get_appearance_mode()) # Set initial value
        self.theme_option.grid(row=2, column=0, padx=(150, 20), pady=5, sticky="w")

        # Account section
        ctk.CTkLabel(self, text="Account", font=ctk.CTkFont(size=18, weight="bold")).grid(row=3, column=0, padx=20, pady=(20, 5), sticky="w")
        
        ctk.CTkButton(self, text="Change Password", width=200).grid(row=4, column=0, padx=20, pady=5, sticky="w")
        ctk.CTkButton(self, text="Update Profile Info", width=200).grid(row=5, column=0, padx=20, pady=5, sticky="w")
        
    def change_appearance_mode_event(self, new_appearance_mode: str):
        """Sets the new appearance mode."""
        ctk.set_appearance_mode(new_appearance_mode)