#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
# --- MONKEY-PATCH FOR SQLITE/JSONFIELD ---
# This is the definitive fix to prevent the "no such function: JSON_VALID" error on older SQLite versions.
from django.db.backends.sqlite3.base import DatabaseWrapper
DatabaseWrapper.features_class.supports_json_field_check_constraint = False

import os
import sys
import dotenv


def main():
    """Run administrative tasks."""
    dotenv.load_dotenv()
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == "__main__":
    main()
