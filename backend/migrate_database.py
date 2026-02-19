#!/usr/bin/env python3
"""
Database Migration Script
This script adds the new emotion columns to the existing feedback table
"""

import sqlite3
import os

def migrate_database():
    """Add emotion columns to existing feedback table"""
    # Check multiple possible locations for the database
    possible_paths = [
        os.path.join(os.path.dirname(__file__), 'screening_test.db'),
        os.path.join(os.path.dirname(__file__), 'instance', 'screening_test.db'),
        'screening_test.db'
    ]
    
    db_path = None
    for path in possible_paths:
        if os.path.exists(path):
            db_path = path
            break
    
    if not db_path:
        print("Database not found. No migration needed.")
        return
    
    print(f"Found database at: {db_path}")
    
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # Check if columns already exist
        cursor.execute("PRAGMA table_info(feedback)")
        columns = [column[1] for column in cursor.fetchall()]
        print(f"Existing columns: {columns}")
        
        new_columns = [
            ('primary_emotion', 'VARCHAR(50)'),
            ('primary_emoji', 'VARCHAR(10)'),
            ('emotion_display', 'VARCHAR(100)')
        ]
        
        for column_name, column_type in new_columns:
            if column_name not in columns:
                print(f"Adding column: {column_name}")
                cursor.execute(f"ALTER TABLE feedback ADD COLUMN {column_name} {column_type}")
            else:
                print(f"Column {column_name} already exists")
        
        conn.commit()
        conn.close()
        
        print("✅ Database migration completed successfully!")
        
    except Exception as e:
        print(f"❌ Migration failed: {e}")

if __name__ == "__main__":
    print("=== Database Migration ===")
    migrate_database()