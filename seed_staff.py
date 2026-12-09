"""Create the three Bench & Bolt staff profiles.

There is no sign-up page. Run this once from the project folder:

    python seed_staff.py

It creates any missing profile and prints its password ONE time.
Write the passwords down; only a hash is stored in the database.

To give every profile a new password (for example before a review):

    python seed_staff.py --reset-passwords
"""

import os
import secrets
import sys

from database import StaffRepository
from services import StaffService


def new_password():
    return secrets.token_urlsafe(9)


def main(database_path=None, reset=False):
    if database_path is None:
        database_path = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "instance", "bench_bolt.db"
        )

    service = StaffService(StaffRepository(database_path))
    printed = []

    for profile in StaffService.PROFILES:
        exists = service.repository.get_by_username(profile["username"]) is not None

        if not exists:
            password = new_password()
            service.create_staff(profile["username"], profile["display_name"], profile["role"], password)
            printed.append((profile, password, "created"))
        elif reset:
            password = new_password()
            service.set_password(profile["username"], password)
            printed.append((profile, password, "new password"))
        else:
            printed.append((profile, None, "already exists"))

    print("\nBench & Bolt staff profiles\n")
    for profile, password, note in printed:
        shown = password if password else "(unchanged; use --reset-passwords for a new one)"
        print(f"  {profile['display_name']:<14} {profile['role']:<17} username: {profile['username']:<14} password: {shown}")
    print("\nPasswords are shown only now. Only a hash is saved.\n")
    return printed


if __name__ == "__main__":
    main(reset="--reset-passwords" in sys.argv)
