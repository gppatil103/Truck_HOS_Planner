from django.db.backends.sqlite3.base import DatabaseWrapper as SQLiteDatabaseWrapper

class DatabaseWrapper(SQLiteDatabaseWrapper):
    """
    Custom SQLite backend to disable JSON_VALID check on older SQLite versions.
    """
    features_class = type('DatabaseFeatures', (SQLiteDatabaseWrapper.features_class,), {'supports_json_field_check_constraint': False})