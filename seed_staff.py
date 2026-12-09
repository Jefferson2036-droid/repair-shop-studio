"""Create the three Bench & Bolt staff profiles.

There is no sign-up page. Run this once from the project folder:

    python seed_staff.py

It creates any missing profile with its demo password (listed in the
README) and resets the others back to their demo password. The database
stores only a hash of each password.
"""

import os

from database import StaffRepository
from services import StaffService


def main(database_path=None):
    if database_path is None:
        database_path = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "instance", "bench_bolt.db"
        )

    service = StaffService(StaffRepository(database_path))
    results = []

    for profile in StaffService.PROFILES:
        if service.repository.get_by_username(profile["username"]) is None:
            service.create_staff(
                profile["username"], profile["display_name"], profile["role"], profile["password"]
            )
            results.append((profile, "created"))
        else:
            service.set_password(profile["username"], profile["password"])
            results.append((profile, "password reset to demo password"))

    print("\nBench & Bolt staff profiles (demo passwords, fictional data)\n")
    for profile, note in results:
        print(f"  {profile['display_name']:<14} {profile['role']:<17} "
              f"username: {profile['username']:<14} password: {profile['password']:<18} ({note})")
    print()
    return results


if __name__ == "__main__":
    main()
