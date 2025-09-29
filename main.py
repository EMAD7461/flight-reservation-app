import tkinter as tk
from home import HomePage
from booking import BookingPage
from reservations import ReservationsPage
from database import initialize_db

class FlightApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Flight Reservation App")
        self.geometry("700x500")

        initialize_db()

        container = tk.Frame(self)
        container.pack(side="top", fill="both", expand=True)
        container.grid_rowconfigure(0, weight=1)
        container.grid_columnconfigure(0, weight=1)

        self.frames = {}
        pages = {"HomePage": HomePage, "BookingPage": BookingPage, "ReservationsPage": ReservationsPage}

        for name, PageClass in pages.items():
            page = PageClass(container, self)
            self.frames[name] = page
            page.grid(row=0, column=0, sticky="nsew")

        self.show_frame("HomePage")

    def show_frame(self, page_name):
        frame = self.frames[page_name]
        frame.tkraise()


if __name__ == "__main__":
    app = FlightApp()
    app.mainloop()
