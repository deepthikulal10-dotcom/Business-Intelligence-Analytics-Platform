def create_database(self):
    conn = self.connect()
    cursor = conn.cursor()

    # Users Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL,
        role TEXT DEFAULT 'User'
    )
    """)

    # Uploaded Files
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS uploaded_files(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        filename TEXT,
        upload_date TEXT,
        rows INTEGER,
        columns INTEGER
    )
    """)

    # Analysis History
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS analysis_history(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        filename TEXT,
        analysis_type TEXT,
        created_at TEXT
    )
    """)

    conn.commit()
    conn.close()
    