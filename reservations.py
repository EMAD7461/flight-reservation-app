import tkinter as tk
from tkinter import ttk, messagebox
from database import get_reservations, delete_reservation
from edit_reservation import EditReservationPage

class ReservationsPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        tk.Label(self, text="All Reservations", font=("Arial", 16, "bold")).pack(pady=10)

        # Define columns for Treeview
        columns = ("id", "name", "flight_number", "departure", "destination", "date", "seat_number")
        self.tree = ttk.Treeview(self, columns=columns, show="headings")
        for col in columns:
            self.tree.heading(col, text=col.replace("_", " ").title())
            self.tree.column(col, width=100)
        self.tree.pack(fill="both", expand=True, padx=20, pady=10)

        # Buttons frame
        frame = tk.Frame(self)
        frame.pack(pady=10)

        tk.Button(frame, text="Edit", bg="#4CAF50", fg="white", command=self.edit_selected).grid(row=0, column=0, padx=10)
        tk.Button(frame, text="Delete", bg="#f44336", fg="white", command=self.delete_selected).grid(row=0, column=1, padx=10)

        # Refresh button to reload the latest reservations
        tk.Button(frame, text="Refresh", bg="#FF9800", fg="white", command=self.load_reservations).grid(row=0, column=2, padx=10)

        # Back button
        tk.Button(frame, text="Back to Home", bg="#2196F3", fg="white",
                  command=lambda: controller.show_frame("HomePage")).grid(row=0, column=3, padx=10)

        # Load reservations on page init
        self.load_reservations()

    def load_reservations(self):
        """Reload the reservation table"""
        for row in self.tree.get_children():
            self.tree.delete(row)
        for res in get_reservations():
            self.tree.insert("", "end", values=(res["id"], res["name"], res["flight_number"],
                                                res["departure"], res["destination"], res["date"], res["seat_number"]))

    def get_selected_reservation(self):
        """Get the currently selected reservation"""
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Select", "Please select a reservation!")
            return None
        vals = self.tree.item(selected)["values"]
        return {"id": vals[0], "name": vals[1], "flight_number": vals[2],
                "departure": vals[3], "destination": vals[4], "date": vals[5], "seat_number": vals[6]}

    def edit_selected(self):
        """Open EditReservationPage for selected reservation"""
        res = self.get_selected_reservation()
        if res:
            EditReservationPage(self, res, self.load_reservations)

    def delete_selected(self):
        """Delete the selected reservation"""
        res = self.get_selected_reservation()
        if res:
            if messagebox.askyesno("Confirm Delete", f"Delete reservation for {res['name']}?"):
                try:
                    delete_reservation(res["id"])
                    messagebox.showinfo("Deleted", "Reservation deleted successfully!")
                    self.load_reservations()
                except Exception as e:
                    messagebox.showerror("Error", str(e))
