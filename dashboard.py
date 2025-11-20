import customtkinter as ctk

class DashboardPage(ctk.CTkFrame):
    """
    The main Dashboard/Home page of the application.
    """
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)
        
        self.grid_rowconfigure((0, 1, 2), weight=1)
        self.grid_columnconfigure((0, 1), weight=1)

        ctk.CTkLabel(self, text="Welcome to Signify ISL!", font=ctk.CTkFont(size=28, weight="bold")).grid(row=0, column=0, columnspan=2, padx=20, pady=20, sticky="nw")
        
        # --- Recent Activity Card ---
        self.create_card("Recent Activity", "You completed 5 new signs yesterday.", 1, 0)
        
        # --- Progress Card ---
        self.create_card("Your Progress", "Mastered: 85 signs (75% complete)", 1, 1)
        
        # --- Quick Links Card ---
        self.create_quick_links(2, 0, 2)


    def create_card(self, title, content, row, column):
        """Helper to create stylized information cards."""
        card = ctk.CTkFrame(self, corner_radius=10, fg_color=("white", "gray10"))
        card.grid(row=row, column=column, padx=20, pady=10, sticky="nsew")
        card.grid_columnconfigure(0, weight=1)
        
        ctk.CTkLabel(card, text=title, font=ctk.CTkFont(size=18, weight="bold")).grid(row=0, column=0, padx=15, pady=(15, 5), sticky="w")
        ctk.CTkLabel(card, text=content, wraplength=350, justify="left").grid(row=1, column=0, padx=15, pady=(5, 15), sticky="w")
        
        # Add a subtle button/link
        ctk.CTkButton(card, text="View Details >", fg_color="transparent", text_color=("blue", "lightblue"), 
                      hover_color=("gray90", "gray20")).grid(row=2, column=0, padx=15, pady=(0, 15), sticky="e")

    def create_quick_links(self, row, column, columnspan):
        """Card for quick actions."""
        card = ctk.CTkFrame(self, corner_radius=10, fg_color=("white", "gray10"))
        card.grid(row=row, column=column, columnspan=columnspan, padx=20, pady=10, sticky="nsew")
        card.grid_columnconfigure((0, 1, 2), weight=1)
        
        ctk.CTkLabel(card, text="Quick Actions", font=ctk.CTkFont(size=18, weight="bold")).grid(row=0, column=0, columnspan=3, padx=15, pady=(15, 10), sticky="w")
        
        # Action buttons (these would typically trigger view changes in the AppFrame)
        ctk.CTkButton(card, text="Start Practice", command=lambda: print("Navigate to Practice")).grid(row=1, column=0, padx=10, pady=15, sticky="ew")
        ctk.CTkButton(card, text="Browse Dictionary", command=lambda: print("Navigate to Dictionary")).grid(row=1, column=1, padx=10, pady=15, sticky="ew")
        ctk.CTkButton(card, text="Review Flashcards", command=lambda: print("Navigate to Flashcards")).grid(row=1, column=2, padx=10, pady=15, sticky="ew")