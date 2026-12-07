import customtkinter as ctk
from tkinter import END
from datetime import datetime
import threading
import time
from simulator import TrafficSimulator

from load_balancer import *

# -----------------------------
# Theme
# -----------------------------
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# -----------------------------
# Colors
# -----------------------------
BACKGROUND = "#10141F"
CARD = "#1B2433"
BLUE = "#00C2FF"
GREEN = "#22C55E"
RED = "#EF4444"
YELLOW = "#F59E0B"
WHITE = "#F8FAFC"

# -----------------------------
# Global Variables
# -----------------------------
request_count = 0
balanced_requests = 0
dropped_requests = 0

server_cards = []
server_progress = []
server_status = []
server_load_labels = []
server_request_labels = []


# -----------------------------
# Main Dashboard
# -----------------------------
class Dashboard(ctk.CTk):

    def __init__(self):

        super().__init__()

        self.title("Adaptive Network Load Balancer")

        self.geometry("1400x600")

        self.resizable(True, True)

        self.configure(fg_color=BACKGROUND)

        # Main Scrollable Frame
        self.scroll_frame = ctk.CTkScrollableFrame(
            self,
            fg_color=BACKGROUND,
            corner_radius=0
        )

        self.scroll_frame.pack(
            fill="both",
            expand=True
        )
        self.scroll_frame.grid_columnconfigure(0, weight=1)

        self.center_window()

        self.create_header()

        self.create_network_topology()

        self.create_server_cards()

        self.simulator = TrafficSimulator(self)

    # -----------------------------
    # Center Window
    # -----------------------------

    def center_window(self):

        width = 1400
        height = 850

        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()

        x = int((screen_width-width)/2)
        y = int((screen_height-height)/2)

        self.geometry(f"{width}x{height}+{x}+{y}")

    # -----------------------------
    # Header
    # -----------------------------

    def create_header(self):

        header = ctk.CTkFrame(
            self.scroll_frame,
            fg_color=CARD,
            height=90,
            corner_radius=15
        )

        header.pack(
            fill="x",
            padx=20,
            pady=15
        )

        title = ctk.CTkLabel(
            header,
            text="🌐 Adaptive Network Load Balancer",
            font=("Segoe UI",30,"bold"),
            text_color=BLUE
        )

        title.pack(
            side="left",
            padx=25,
            pady=20
        )

        self.health_label = ctk.CTkLabel(
            header,
            text="🟢 HEALTHY",
            font=("Segoe UI",18,"bold"),
            text_color=GREEN
        )

        self.health_label.pack(
            side="right",
            padx=25
        )

        self.clock_label = ctk.CTkLabel(
            header,
            text="",
            font=("Consolas",18),
            text_color=WHITE
        )

        self.clock_label.pack(
            side="right",
            padx=20
        )

    # -----------------------------
    # Network Topology
    # -----------------------------

    def create_network_topology(self):

        topology = ctk.CTkFrame(
            self.scroll_frame,
            fg_color="transparent"
        )

        topology.pack(
            pady=10
        )

        ctk.CTkLabel(
            topology,
            text="CLIENT REQUESTS",
            font=("Segoe UI",18,"bold"),
            text_color=WHITE
        ).pack()

        ctk.CTkLabel(
            topology,
            text="│",
            font=("Consolas",18),
            text_color=BLUE
        ).pack()

        ctk.CTkLabel(
            topology,
            text="▼",
            font=("Consolas",20),
            text_color=BLUE
        ).pack()

        lb = ctk.CTkFrame(
            topology,
            fg_color=BLUE,
            width=250,
            height=60,
            corner_radius=15
        )

        lb.pack(
            pady=8
        )

        ctk.CTkLabel(
            lb,
            text="LOAD BALANCER",
            font=("Segoe UI",18,"bold"),
            text_color="black"
        ).place(
            relx=0.5,
            rely=0.5,
            anchor="center"
        )

        ctk.CTkLabel(
            topology,
            text="╱        │        ╲",
            font=("Consolas",18),
            text_color=WHITE
        ).pack()

    # -----------------------------
    # Server Cards
    # -----------------------------

    def create_server_cards(self):

        cards = ctk.CTkFrame(
            self.scroll_frame,
            fg_color="transparent"
        )

        cards.pack(
            pady=10
        )

        for i in range(3):

            card = ctk.CTkFrame(
                cards,
                width=320,
                height=220,
                fg_color=CARD,
                corner_radius=18
            )

            card.grid(
                row=0,
                column=i,
                padx=18
            )

            ctk.CTkLabel(
                card,
                text=f"SERVER {i+1}",
                font=("Segoe UI",20,"bold"),
                text_color=BLUE
            ).pack(
                pady=(18,5)
            )

            status = ctk.CTkLabel(
                card,
                text="🟢 ONLINE",
                font=("Segoe UI",15,"bold"),
                text_color=GREEN
            )

            status.pack()

            progress = ctk.CTkProgressBar(
                card,
                width=220,
                progress_color=GREEN
            )

            progress.pack(
                pady=18
            )

            progress.set(0)

            load = ctk.CTkLabel(
                card,
                text="Load : 0%",
                font=("Segoe UI",15),
                text_color=WHITE
            )

            load.pack()

            requests = ctk.CTkLabel(
                card,
                text="Requests : 0",
                font=("Segoe UI",15),
                text_color=WHITE
            )

            requests.pack(
                pady=(5,12)
            )

            server_cards.append(card)
            server_progress.append(progress)
            server_status.append(status)
            server_load_labels.append(load)
            server_request_labels.append(requests)

        # -----------------------------
    # Bottom Layout
    # -----------------------------

    def create_bottom_layout(self):

        bottom = ctk.CTkFrame(
            self.scroll_frame,
            fg_color="transparent"
        )

        bottom.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=15
        )

        self.create_left_panel(bottom)

        self.create_right_panel(bottom)

    # -----------------------------
    # Left Panel
    # -----------------------------

    def create_left_panel(self,parent):

        left = ctk.CTkFrame(
            parent,
            fg_color=CARD,
            corner_radius=15
        )

        left.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(0,10)
        )

        title = ctk.CTkLabel(
            left,
            text="📜 LIVE NETWORK TRAFFIC",
            font=("Segoe UI",20,"bold"),
            text_color=BLUE
        )

        title.pack(
            pady=15
        )

        self.log_box = ctk.CTkTextbox(
            left,
            width=650,
            height=330,
            font=("Consolas",14)
        )

        self.log_box.pack(
            padx=20,
            pady=10
        )

        self.log_box.insert(
            "end",
            "System Started...\n"
        )

        controls = ctk.CTkFrame(
            left,
            fg_color="transparent"
        )

        controls.pack(
            pady=15
        )

        self.btn10 = ctk.CTkButton(
            controls,
            text="Generate 10",
            width=120
        )

        self.btn10.grid(
            row=0,
            column=0,
            padx=5
        )

        self.btn50 = ctk.CTkButton(
            controls,
            text="Generate 50",
            width=120
        )

        self.btn50.grid(
            row=0,
            column=1,
            padx=5
        )

        self.btn100 = ctk.CTkButton(
            controls,
            text="Generate 100",
            width=120
        )

        self.btn100.grid(
            row=0,
            column=2,
            padx=5
        )

        self.btn1000 = ctk.CTkButton(
            controls,
            text="Generate 1000",
            width=120
        )
        ctk.CTkLabel(
            left,
            text="Auto Traffic",
            font=("Segoe UI",16,"bold")
        ).pack(pady=(20,5))
        self.auto_switch = ctk.CTkSwitch(
                left,
                text="Enable Auto Traffic",
                command=self.toggle_auto
            )

        self.auto_switch.pack(pady=10)

        ctk.CTkLabel(
            left,
            text="Traffic Speed",
            font=("Segoe UI",16,"bold")
        ).pack(pady=(15,5))

        self.speed_option = ctk.CTkOptionMenu(
            left,
            values=[
                "Slow",
                "Medium",
                "Fast"
            ],
            command=self.change_speed
        )

        self.speed_option.pack(pady=10)

        self.speed_option.set("Medium")

        self.btn1000.grid(
            row=0,
            column=3,
            padx=5
        )

    # -----------------------------
    # Right Panel
    # -----------------------------

    def create_right_panel(self,parent):

        right = ctk.CTkFrame(
            parent,
            width=330,
            fg_color=CARD,
            corner_radius=15
        )

        right.pack(
            side="right",
            fill="y"
        )

        ctk.CTkLabel(
            right,
            text="📊 NETWORK STATISTICS",
            font=("Segoe UI",20,"bold"),
            text_color=BLUE
        ).pack(
            pady=20
        )

        self.total_label = ctk.CTkLabel(
            right,
            text="Total Requests : 0",
            font=("Segoe UI",16)
        )

        self.total_label.pack(
            pady=8
        )

        self.balance_label = ctk.CTkLabel(
            right,
            text="Balanced Requests : 0",
            font=("Segoe UI",16)
        )

        self.balance_label.pack(
            pady=8
        )

        self.drop_label = ctk.CTkLabel(
            right,
            text="Dropped Requests : 0",
            font=("Segoe UI",16)
        )

        self.drop_label.pack(
            pady=8
        )

        self.avg_label = ctk.CTkLabel(
            right,
            text="Average Load : 0%",
            font=("Segoe UI",16)
        )

        self.avg_label.pack(
            pady=8
        )

        self.response_label = ctk.CTkLabel(
            right,
            text="Response Time : 0 ms",
            font=("Segoe UI",16)
        )

        self.response_label.pack(
            pady=8
        )

        ctk.CTkLabel(
            right,
            text="SERVER CONTROLS",
            font=("Segoe UI",18,"bold"),
            text_color=BLUE
        ).pack(
            pady=(30,10)
        )

        self.server1_btn = ctk.CTkButton(
            right,
            text="Toggle Server 1"
        )

        self.server1_btn.pack(
            pady=5,
            padx=20,
            fill="x"
        )

        self.server2_btn = ctk.CTkButton(
            right,
            text="Toggle Server 2"
        )

        self.server2_btn.pack(
            pady=5,
            padx=20,
            fill="x"
        )

        self.server3_btn = ctk.CTkButton(
            right,
            text="Toggle Server 3"
        )

        self.server3_btn.pack(
            pady=5,
            padx=20,
            fill="x"
        )

        self.reset_btn = ctk.CTkButton(
            right,
            text="Reset Network",
            fg_color="#E74C3C",
            hover_color="#C0392B"
        )

        self.reset_btn.pack(
            pady=25,
            padx=20,
            fill="x"
        )
        # -----------------------------
    # Live Clock
    # -----------------------------

    def update_clock(self):

        current = datetime.now().strftime("%d-%m-%Y   %H:%M:%S")

        self.clock_label.configure(
            text=current
        )

        self.after(
            1000,
            self.update_clock
        )
    def update_dashboard(self):

        total_load = 0

        active_servers = 0

        for i, server in enumerate(servers):

            if server.online:

                server_progress[i].set(server.load / 100)

                server_status[i].configure(

                    text="🟢 ONLINE",

                    text_color=GREEN

                )

            else:

                server_progress[i].set(0)

                server_status[i].configure(

                    text="🔴 OFFLINE",

                    text_color=RED

                )

            server_load_labels[i].configure(

                text=f"Load : {server.load}%"

            )

            server_request_labels[i].configure(

                text=f"Requests : {server.requests}"

            )

            if server.online:

                total_load += server.load

                active_servers += 1

        if active_servers > 0:

            avg = int(total_load / active_servers)

        else:

            avg = 0

        self.avg_label.configure(

            text=f"Average Load : {avg}%"

        )

        self.total_label.configure(

            text=f"Total Requests : {request_count}"

        )

        self.balance_label.configure(

            text=f"Balanced Requests : {balanced_requests}"

        )

        self.drop_label.configure(

            text=f"Dropped Requests : {dropped_requests}"

        )

        if avg < 50:

            self.health_label.configure(

                text="🟢 HEALTHY",

                text_color=GREEN

            )

        elif avg < 80:

            self.health_label.configure(

                text="🟡 MODERATE",

                text_color=YELLOW

            )

        else:

            self.health_label.configure(

                text="🔴 CRITICAL",

                text_color=RED
            )
    def generate_requests(self, total):

        global request_count

        global balanced_requests

        global dropped_requests

        for i in range(total):

            server = assign_request()

            if server is None:

                dropped_requests += 1

                self.log_box.insert(

                    "end",

                    "No Server Available\n"

                )

            else:

                request_count += 1

                balanced_requests += 1

                now = datetime.now().strftime("%H:%M:%S")

                self.log_box.insert(

                    "end",

                    f"{now}   Request {request_count} → {server.name}\n"

                )

        self.log_box.see("end")

        self.update_dashboard()

    def toggle_auto(self):

        if self.auto_switch.get() == 1:

            self.simulator.start()

            self.log_box.insert(
                "end",
                "Auto Traffic Started\n"
            )

        else:

            self.simulator.stop()

            self.log_box.insert(
                "end",
                "Auto Traffic Stopped\n"
            )

        self.log_box.see("end")

    def change_speed(self, value):

        if value == "Slow":

            self.simulator.set_speed(1.5)

        elif value == "Medium":

            self.simulator.set_speed(0.8)

        else:

            self.simulator.set_speed(0.3)

        self.log_box.insert(
            "end",
            f"Traffic Speed : {value}\n"
        )

        self.log_box.see("end")

    def toggle_server(self, index):

        toggle_server(index)

        state = "ONLINE"

        if not servers[index].online:

            state = "OFFLINE"

        self.log_box.insert(

            "end",

            f"{servers[index].name} is now {state}\n"

        )

        self.log_box.see("end")

        self.update_dashboard()

    def reset_network(self):

        global request_count
        global balanced_requests
        global dropped_requests

        request_count = 0
        balanced_requests = 0
        dropped_requests = 0

        for server in servers:

            server.load = 0
            server.requests = 0
            server.online = True

        self.log_box.delete("1.0","end")

        self.log_box.insert(
            "end",
            "System Reset Successfully\n"
        )

        self.update_dashboard()

    def auto_reduce(self):

        reduce_load()

        self.update_dashboard()

        self.after(
            1000,
            self.auto_reduce
        )

    # -----------------------------
    # Start UI
    # -----------------------------

    def start(self):

        self.create_bottom_layout()

        self.update_clock()

        self.btn10.configure(

            command=lambda: print("button works")

        )

        self.btn50.configure(

            command=lambda: self.generate_requests(50)

        )

        self.btn100.configure(

            command=lambda: self.generate_requests(100)

        )

        self.btn1000.configure(

            command=lambda: self.generate_requests(1000)

        )
        self.server1_btn.configure(

                command=lambda:self.toggle_server(0)

            )

        self.server2_btn.configure(

            command=lambda:self.toggle_server(1)

            )

        self.server3_btn.configure(

            command=lambda:self.toggle_server(2)

            )

        self.reset_btn.configure(
                command=self.reset_network
            )

        self.update_dashboard()

        self.auto_reduce()

        self.update_clock()

        self.mainloop()


def open_dashboard():

        app = Dashboard()

        app.start()


if __name__ == "__main__":

    open_dashboard()


