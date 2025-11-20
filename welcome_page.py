import customtkinter as ctk
import tkinter as tk

class WelcomePage(ctk.CTkFrame):
    """
    The main container for the pre-login views (Welcome, Login, Signup).
    """
    def __init__(self, master, on_login_success, **kwargs):
        super().__init__(master, **kwargs)
        self.on_login_success = on_login_success
        self.current_view = None

        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)

        self.show_login() # Start on the Login page

    def switch_view(self, new_view_class):
        """Switches the current displayed frame (Login <-> Signup)."""
        if self.current_view:
            self.current_view.destroy()
            
        if new_view_class == LoginPage:
            # Pass a reference to the switch_view method for navigation back/forth
            self.current_view = LoginPage(self, switch_to_signup=lambda: self.switch_view(SignupPage), on_login_success=self.on_login_success)
        elif new_view_class == SignupPage:
            self.current_view = SignupPage(self, switch_to_login=lambda: self.switch_view(LoginPage))

        self.current_view.grid(row=0, column=0, sticky="nsew")

    def show_login(self):
        self.switch_view(LoginPage)

    def show_signup(self):
        self.switch_view(SignupPage)

class LoginPage(ctk.CTkFrame):
    """
    The user login interface.
    """
    def __init__(self, master, switch_to_signup, on_login_success, **kwargs):
        super().__init__(master, **kwargs)
        self.switch_to_signup = switch_to_signup
        self.on_login_success = on_login_success
        
        # --- UI Setup ---
        login_frame = ctk.CTkFrame(self, width=300, corner_radius=10)
        login_frame.pack(expand=True, padx=40, pady=40)

        ctk.CTkLabel(login_frame, text="Signify Login", font=ctk.CTkFont(size=24, weight="bold")).pack(pady=20)

        self.username_entry = ctk.CTkEntry(login_frame, placeholder_text="Username or Email", width=250)
        self.username_entry.pack(pady=10)

        self.password_entry = ctk.CTkEntry(login_frame, placeholder_text="Password", show="*", width=250)
        self.password_entry.pack(pady=10)

        login_button = ctk.CTkButton(login_frame, text="Login", width=250, command=self.attempt_login)
        login_button.pack(pady=20)

        # Switch to Signup link
        ctk.CTkLabel(login_frame, text="Don't have an account?").pack(pady=(0, 5))
        signup_link = ctk.CTkButton(login_frame, text="Sign Up Here", width=250, fg_color="transparent", 
                                    text_color=("gray10", "gray90"), command=self.switch_to_signup)
        signup_link.pack(pady=(0, 10))


    def attempt_login(self):
        """Placeholder for actual login logic."""
        username = self.username_entry.get()
        password = self.password_entry.get()
        
        # --- Authentication Logic Placeholder ---
        if username and password:
            print(f"Attempting login for: {username}")
            # In a real app, you would check credentials here (e.g., Firebase, database)
            
            # Simulate successful login
            self.on_login_success(user_data={"username": username})
        else:
            print("Please enter both username and password.")
            # You would show an error message in the UI instead of printing


class SignupPage(ctk.CTkFrame):
    """
    The user registration interface.
    """
    def __init__(self, master, switch_to_login, **kwargs):
        super().__init__(master, **kwargs)
        self.switch_to_login = switch_to_login

        # --- UI Setup ---
        signup_frame = ctk.CTkFrame(self, width=300, corner_radius=10)
        signup_frame.pack(expand=True, padx=40, pady=40)

        ctk.CTkLabel(signup_frame, text="Create Account", font=ctk.CTkFont(size=24, weight="bold")).pack(pady=20)

        self.email_entry = ctk.CTkEntry(signup_frame, placeholder_text="Email", width=250)
        self.email_entry.pack(pady=10)
        
        self.username_entry = ctk.CTkEntry(signup_frame, placeholder_text="Username", width=250)
        self.username_entry.pack(pady=10)

        self.password_entry = ctk.CTkEntry(signup_frame, placeholder_text="Password", show="*", width=250)
        self.password_entry.pack(pady=10)

        register_button = ctk.CTkButton(signup_frame, text="Register", width=250, command=self.attempt_signup)
        register_button.pack(pady=20)

        # Switch to Login link
        ctk.CTkLabel(signup_frame, text="Already have an account?").pack(pady=(0, 5))
        login_link = ctk.CTkButton(signup_frame, text="Log In Here", width=250, fg_color="transparent", 
                                    text_color=("gray10", "gray90"), command=self.switch_to_login)
        login_link.pack(pady=(0, 10))

    def attempt_signup(self):
        """Placeholder for actual signup logic."""
        email = self.email_entry.get()
        username = self.username_entry.get()
        password = self.password_entry.get()
        
        # --- Registration Logic Placeholder ---
        if email and username and password:
            print(f"Attempting registration for: {email}")
            # In a real app, you would create the user in your database/auth system
            
            # Simulate successful signup and switch to login
            print("Registration successful! Please log in.")
            self.switch_to_login()
        else:
            print("Please fill in all fields.")