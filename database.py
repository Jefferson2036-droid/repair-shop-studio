
import sqlite3
import os


class InquiryRepository:
    """Handles saving and retrieving repair inquiries."""

    def __init__(self, database_path):
        self.database_path = database_path
        folder = os.path.dirname(database_path)

        if folder:
            os.makedirs(folder, exist_ok=True)

        self.initialize_database()

    def connect(self):
        connection = sqlite3.connect(self.database_path)
        connection.row_factory = sqlite3.Row
        return connection

    def initialize_database(self):
        connection = self.connect()

        connection.execute("""
            CREATE TABLE IF NOT EXISTS inquiries (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                inquiry_ref TEXT UNIQUE NOT NULL,
                rider_label TEXT NOT NULL,
                bike_type TEXT NOT NULL,
                problem_description TEXT NOT NULL,
                preferred_day TEXT,
                status TEXT NOT NULL DEFAULT 'Pending review',
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
        """)

        connection.execute("""
            CREATE TABLE IF NOT EXISTS inquiry_events (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                inquiry_id INTEGER NOT NULL REFERENCES inquiries(id),
                description TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
        """)

        connection.commit()
        connection.close()

    def add_event(self, inquiry_id, description):
        connection = self.connect()
        connection.execute(
            "INSERT INTO inquiry_events (inquiry_id, description) VALUES (?, ?)",
            (inquiry_id, description)
        )
        connection.commit()
        connection.close()

    def get_events(self, inquiry_id):
        connection = self.connect()
        events = connection.execute("""
            SELECT * FROM inquiry_events
            WHERE inquiry_id = ?
            ORDER BY id DESC
        """, (inquiry_id,)).fetchall()
        connection.close()
        return events

    def create_inquiry(self, inquiry_ref, rider_label, bike_type,
                       problem_description, preferred_day):
        connection = self.connect()

        cursor = connection.execute("""
            INSERT INTO inquiries (
                inquiry_ref,
                rider_label,
                bike_type,
                problem_description,
                preferred_day
            )
            VALUES (?, ?, ?, ?, ?)
        """, (
            inquiry_ref,
            rider_label,
            bike_type,
            problem_description,
            preferred_day
        ))

        inquiry_id = cursor.lastrowid
        connection.commit()
        connection.close()

        return inquiry_id

    def get_all_inquiries(self):
        connection = self.connect()

        inquiries = connection.execute("""
            SELECT * FROM inquiries
            ORDER BY created_at DESC, id DESC
        """).fetchall()

        connection.close()
        return inquiries

    def get_inquiry(self, inquiry_id):
        connection = self.connect()

        inquiry = connection.execute("""
            SELECT * FROM inquiries
            WHERE id = ?
        """, (inquiry_id,)).fetchone()

        connection.close()
        return inquiry

    def update_status(self, inquiry_id, current_status, new_status):
        connection = self.connect()

        cursor = connection.execute("""
            UPDATE inquiries
            SET status = ?
            WHERE id = ? AND status = ?
        """, (new_status, inquiry_id, current_status))

        connection.commit()
        updated = cursor.rowcount == 1
        connection.close()

        return updated


class StaffRepository:
    """Handles saving and retrieving staff accounts."""

    def __init__(self, database_path):
        self.database_path = database_path
        self.initialize_database()

    def connect(self):
        connection = sqlite3.connect(self.database_path)
        connection.row_factory = sqlite3.Row
        return connection

    def initialize_database(self):
        connection = self.connect()

        connection.execute("""
            CREATE TABLE IF NOT EXISTS staff (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                display_name TEXT NOT NULL,
                role TEXT NOT NULL,
                password_hash TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
        """)

        connection.commit()
        connection.close()

    def count_staff(self):
        connection = self.connect()
        count = connection.execute("SELECT COUNT(*) FROM staff").fetchone()[0]
        connection.close()
        return count

    def create_staff(self, username, display_name, role, password_hash):
        connection = self.connect()
        cursor = connection.execute("""
            INSERT INTO staff (username, display_name, role, password_hash)
            VALUES (?, ?, ?, ?)
        """, (username, display_name, role, password_hash))
        connection.commit()
        staff_id = cursor.lastrowid
        connection.close()
        return staff_id

    def set_password_hash(self, username, password_hash):
        connection = self.connect()
        connection.execute(
            "UPDATE staff SET password_hash = ? WHERE username = ?",
            (password_hash, username)
        )
        connection.commit()
        connection.close()

    def get_by_username(self, username):
        connection = self.connect()
        staff = connection.execute(
            "SELECT * FROM staff WHERE username = ?", (username,)
        ).fetchone()
        connection.close()
        return staff

    def get_by_id(self, staff_id):
        connection = self.connect()
        staff = connection.execute(
            "SELECT * FROM staff WHERE id = ?", (staff_id,)
        ).fetchone()
        connection.close()
        return staff
