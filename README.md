
# Flight Reservation App

A simple Python desktop app for booking and managing flight reservations using **Tkinter** and **SQLite**.

## Features
- Book flights (Name, Flight Number, Departure, Destination, Date, Seat Number).
- View all reservations in a table with Edit and Delete actions.
- Edit existing reservations and save updates.
- Delete reservations (with confirmation).
- Uses a local SQLite database (auto-created).

## Quick Start

### Requirements
- Python 3.10 or newer.
- `tkinter` (comes with standard Python on most systems).
- Optional: `Pillow` for icon support:
```bash
pip install pillow
```

### Install & Run
1. Clone or copy the project folder:
```bash
git clone <repo-url>
cd flight_reservation_app
```
2. Run the application:
```bash
python main.py
```

### Project Structure
```
flight_reservation_app/
├── main.py                 # Main application entry (creates the window & pages)
├── home.py                 # Home page GUI
├── booking.py              # Booking form GUI
├── reservations.py         # View and manage reservations
├── edit_reservation.py     # Edit reservation page
├── database.py             # SQLite database helper functions
├── requirements.txt        # Optional dependencies
├── README.md               # This file
└── user_guide.pdf          # User guide (this file)
```

## Database
- The app uses SQLite; DB file (e.g., `reservations.db`) is created in the project folder on first run.
- Table `reservations` example schema:
```sql
CREATE TABLE reservations (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  name TEXT NOT NULL,
  flight_number TEXT NOT NULL,
  departure TEXT NOT NULL,
  destination TEXT NOT NULL,
  date TEXT NOT NULL,
  seat_number TEXT
);
```

## Usage Overview
1. **Book Flight** — Fill in the fields and click **Submit**. You should see a success message.
2. **View Reservations** — See the list of saved reservations. Use **Edit** to modify or **Delete** to remove.
3. **Edit Reservation** — Change fields and save updates; changes persist to the database.
4. **Delete Reservation** — Confirm deletion and the record is removed from DB.

## UI Notes & Tips
- Keep the DB file in the same folder to persist data between sessions.
- You can add an icon using `Pillow` and `root.iconphoto(...)` in `main.py`.
- For nicer tables consider adding the `ttk.Treeview` widget (used in many examples).

## Troubleshooting
- **tkinter not found**: Ensure Python is installed correctly. On Linux, you may need a package such as `python3-tk`.
- **Database errors**: Delete the DB file and run the app to recreate (only if you don't need existing data).

## Contributing
Feel free to open issues or add improvements. Suggested improvements:
- Add search/filter in the reservations view.
- Improve validation on the booking form (e.g., date format, required fields).
- Use virtual environment and add `requirements.txt`.

## Contact
**Mohamed Emad** — developer\n
Email / profile: add your contact details here.
