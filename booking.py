import tkinter as tk
from tkinter import messagebox
from database import add_reservation

class BookingPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        tk.Label(self, text="Book a Flight", font=("Arial", 16, "bold")).pack(pady=20)

        self.entries = {}
        fields = ["Name", "Flight Number", "Departure", "Destination", "Date (YYYY-MM-DD)", "Seat Number"]
        for f in fields:
            tk.Label(self, text=f).pack()
            entry = tk.Entry(self)
            entry.pack(pady=5)
            self.entries[f] = entry

        tk.Button(self, text="Submit Reservation", bg="#4CAF50", fg="white",
                  command=self.submit_reservation).pack(pady=20)

        tk.Button(self, text="Back to Home", bg="#2196F3", fg="white",
                  command=lambda: controller.show_frame("HomePage")).pack(pady=10)

    def submit_reservation(self):
        data = {
            "name": self.entries["Name"].get(),
            "flight_number": self.entries["Flight Number"].get(),
            "departure": self.entries["Departure"].get(),
            "destination": self.entries["Destination"].get(),
            "date": self.entries["Date (YYYY-MM-DD)"].get(),
            "seat_number": self.entries["Seat Number"].get()
        }

        try:
            add_reservation(data)
            messagebox.showinfo("Success", "Reservation saved successfully!")
            for e in self.entries.values():
                e.delete(0, tk.END)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save reservation:\n{str(e)}")
