import tkinter as tk
from tkinter import messagebox
from database import add_reservation, delete_reservation

class EditReservationPage(tk.Toplevel):
    def __init__(self, parent, reservation, refresh_callback):
        super().__init__(parent)
        self.title("Edit Reservation")
        self.geometry("400x400")
        self.reservation = reservation
        self.refresh_callback = refresh_callback

        tk.Label(self, text="Edit Reservation", font=("Arial", 14, "bold")).pack(pady=10)

        self.entries = {}
        fields = ["Name", "Flight Number", "Departure", "Destination", "Date (YYYY-MM-DD)", "Seat Number"]
        for f in fields:
            tk.Label(self, text=f).pack()
            entry = tk.Entry(self)
            entry.pack(pady=5)
            key = f.lower().replace(" (yyyy-mm-dd)", "").replace(" ", "_")
            entry.insert(0, reservation[key])
            self.entries[key] = entry

        tk.Button(self, text="Save Changes", bg="#4CAF50", fg="white",
                  command=self.update_reservation).pack(pady=20)

    def update_reservation(self):
        try:
            delete_reservation(self.reservation["id"])
            data = {k: e.get() for k, e in self.entries.items()}
            add_reservation(data)
            messagebox.showinfo("Success", "Reservation updated successfully!")
            self.refresh_callback()
            self.destroy()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to update reservation:\n{str(e)}")
