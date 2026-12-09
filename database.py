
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

        connection.commit()
        connection.close()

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

    def create_first_staff(self, username, password_hash):
        """Create the first account only if no account exists yet.

        Returns the new id, or None if an account already exists.
        The check and insert run in one transaction so two setup
        attempts at the same time cannot both succeed.
        """
        connection = self.connect()

        try:
            connection.execute("BEGIN IMMEDIATE")
            count = connection.execute("SELECT COUNT(*) FROM staff").fetchone()[0]

            if count > 0:
                connection.rollback()
                return None

            cursor = connection.execute(
                "INSERT INTO staff (username, password_hash) VALUES (?, ?)",
                (username, password_hash)
            )
            connection.commit()
            return cursor.lastrowid
        finally:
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
