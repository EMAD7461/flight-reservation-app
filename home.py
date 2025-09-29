import tkinter as tk

class HomePage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        tk.Label(self, text="Welcome to Flight Reservation App", font=("Arial", 16, "bold")).pack(pady=30)

        tk.Button(self, text="Book Flight", width=20, bg="#4CAF50", fg="white",
                  command=lambda: controller.show_frame("BookingPage")).pack(pady=10)
        tk.Button(self, text="View Reservations", width=20, bg="#2196F3", fg="white",
                  command=lambda: controller.show_frame("ReservationsPage")).pack(pady=10)
