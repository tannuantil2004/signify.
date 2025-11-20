import customtkinter as ctk
import tkinter as tk

# Import the views for the main application
from dashboard import DashboardPage
from content_pages import PracticePage, DictionaryPage, SettingsPage

class AppFrame(ctk.CTkFrame):
    """
    Main application layout frame, including the sidebar navigation.
    """
    def __init__(self, master, on_logout, **kwargs):
        super().__init__(master, **kwargs)
        self.on_logout = on_logout
        
        # Configure grid for sidebar (column 0) and main content (column 1)
        self.grid_columnconfigure(0, weight=0) # Sidebar column
        self.grid_columnconfigure(1, weight=1) # Main content column
        self.grid_rowconfigure(0, weight=1)

        self.views = {
            "Home": DashboardPage,
            "Practice": PracticePage,
            "Dictionary": DictionaryPage,
            "Settings": SettingsPage
        }
        
        self.current_view = None
        self.create_sidebar()
        self.show_view("Home") # Default view

    def create_sidebar(self):
        """Creates the navigation sidebar."""
        self.sidebar_frame = ctk.CTkFrame(self, width=170, corner_radius=0)
        self.sidebar_frame.grid(row=0, column=0, sticky="nsew")
        self.sidebar_frame.grid_rowconfigure(5, weight=1) # Makes space for logout button

        # App Logo/Title
        ctk.CTkLabel(self.sidebar_frame, text="Signify ISL", font=ctk.CTkFont(size=20, weight="bold")).grid(row=0, column=0, padx=20, pady=20)

        # Navigation Buttons
        row_index = 1
        self.nav_buttons = {}
        for name in self.views.keys():
            # Use lambda to pass the view name to the command
            button = ctk.CTkButton(self.sidebar_frame, text=name, 
                                   command=lambda n=name: self.show_view(n))
            button.grid(row=row_index, column=0, padx=20, pady=10, sticky="ew")
            self.nav_buttons[name] = button
            row_index += 1

        # Logout Button (fixed at the bottom)
        logout_button = ctk.CTkButton(self.sidebar_frame, text="Logout", command=self.on_logout, fg_color="red")
        logout_button.grid(row=6, column=0, padx=20, pady=(10, 20), sticky="s")


    def show_view(self, name):
        """Switches the main content area to the selected view."""
        if self.current_view:
            self.current_view.destroy()
            
        # Update button colors to show active page
        for btn_name, button in self.nav_buttons.items():
            if btn_name == name:
                button.configure(fg_color=("blue", "darkblue"))
            else:
                button.configure(fg_color=("gray75", "gray25")) # Default/inactive color
                
        # Create and display the new view
        ViewClass = self.views.get(name)
        if ViewClass:
            self.current_view = ViewClass(master=self)
            self.current_view.grid(row=0, column=1, sticky="nsew", padx=10, pady=10)
        else:
            print(f"Error: View '{name}' not found.")