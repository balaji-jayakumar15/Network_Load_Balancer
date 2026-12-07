import threading
import time


class TrafficSimulator:

    def __init__(self, dashboard):

        self.dashboard = dashboard

        self.running = False

        self.speed = 1.0

        self.thread = None

    # -----------------------------
    # Start Simulation
    # -----------------------------
    def start(self):

        if self.running:
            return

        self.running = True

        self.thread = threading.Thread(
            target=self.run,
            daemon=True
        )

        self.thread.start()

    # -----------------------------
    # Stop Simulation
    # -----------------------------
    def stop(self):

        self.running = False

    # -----------------------------
    # Main Loop
    # -----------------------------
    def run(self):

        while self.running:

            # Generate one request
            self.dashboard.after(
                0,
                lambda: self.dashboard.generate_requests(1)
            )

            time.sleep(self.speed)

    # -----------------------------
    # Traffic Speed
    # -----------------------------
    def set_speed(self, value):

        self.speed = value