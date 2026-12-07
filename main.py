import customtkinter as ctk
from PIL import Image
import os

# Import dashboard
import dashboard

# -------------------------------
# CustomTkinter Theme
# -------------------------------
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class SplashScreen(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Adaptive Network Load Balancer")
        self.geometry("1000x650")
        self.resizable(False, False)

        self.center_window()

        self.configure(fg_color="#10141F")

        self.create_widgets()

    # -----------------------------------
    # Center Window
    # -----------------------------------

    def center_window(self):

        width = 1000
        height = 650

        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()

        x = int((screen_width - width) / 2)
        y = int((screen_height - height) / 2)

        self.geometry(f"{width}x{height}+{x}+{y}")

    # -----------------------------------
    # UI
    # -----------------------------------

    def create_widgets(self):

        # Title
        title = ctk.CTkLabel(
            self,
            text="🌐 Adaptive Network Load Balancer",
            font=("Segoe UI", 34, "bold"),
            text_color="#00C2FF"
        )

        title.pack(pady=(40, 10))

        subtitle = ctk.CTkLabel(
            self,
            text="Server Failure Detection & Real-Time Traffic Monitoring",
            font=("Segoe UI", 18),
            text_color="white"
        )

        subtitle.pack()

        # ---------------- Logo ----------------

        logo_path = "assets/logo.png"

        if os.path.exists(logo_path):

            image = ctk.CTkImage(
                light_image=Image.open(logo_path),
                dark_image=Image.open(logo_path),
                size=(220, 220)
            )

            logo = ctk.CTkLabel(
                self,
                image=image,
                text=""
            )

            logo.pack(pady=30)

        else:

            placeholder = ctk.CTkFrame(
                self,
                width=220,
                height=220,
                fg_color="#1C2333",
                corner_radius=15
            )

            placeholder.pack(pady=30)

            ctk.CTkLabel(
                placeholder,
                text="LOGO",
                font=("Segoe UI", 26, "bold"),
                text_color="gray"
            ).place(relx=0.5, rely=0.5, anchor="center")

        # ---------------- Description ----------------

        description = ctk.CTkLabel(
            self,
            text=(
                "Simulates intelligent traffic distribution using\n"
                "Adaptive Least Load Algorithm with\n"
                "Real-Time Server Monitoring."
            ),
            justify="center",
            font=("Segoe UI", 16),
            text_color="#D1D5DB"
        )

        description.pack(pady=20)

        # ---------------- Button ----------------

        start_btn = ctk.CTkButton(
            self,
            text="Start Simulation",
            width=220,
            height=50,
            font=("Segoe UI", 18, "bold"),
            fg_color="#00C2FF",
            hover_color="#0097C7",
            text_color="black",
            command=self.open_dashboard
        )

        start_btn.pack(pady=25)

        # Footer

        footer = ctk.CTkLabel(
            self,
            text="Computer Networks Final Year Project",
            font=("Segoe UI", 12),
            text_color="gray"
        )

        footer.pack(side="bottom", pady=20)

    # -----------------------------------
    # Open Dashboard
    # -----------------------------------

    def open_dashboard(self):

        self.destroy()

        dashboard.open_dashboard()


# -----------------------------------
# Run
# -----------------------------------

if __name__ == "__main__":

    app = SplashScreen()

    app.mainloop()