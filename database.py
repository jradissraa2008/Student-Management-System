"""
Database module for Student Management System.
Handles SQLite connection, table creation, and CRUD operations.
"""

import sqlite3
from pathlib import Path
from typing import List, Optional, Tuple, Dict, Any


class Database:
    """SQLite database manager for student records."""

    def __init__(self, db_path: str = "students.db"):
        self.db_path = Path(db_path)
        self.conn: Optional[sqlite3.Connection] = None
        self._connect()
        self._create_tables()

    def _connect(self) -> None:
        """Establish database connection."""
        self.conn = sqlite3.connect(str(self.db_path))
        self.conn.row_factory = sqlite3.Row  # Access columns by name

    def _create_tables(self) -> None:
        """Create students table if it does not exist."""
        query = """
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT UNIQUE NOT NULL,
            first_name TEXT NOT NULL,
            last_name TEXT NOT NULL,
            email TEXT,
            phone TEXT,
            date_of_birth TEXT,
            gender TEXT,
            address TEXT,
            enrollment_date TEXT,
            program TEXT,
            year_level INTEGER,
            status TEXT DEFAULT 'Active',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
        cursor = self.conn.cursor()
        cursor.execute(query)
        self.conn.commit()

    def add_student(self, data: Dict[str, Any]) -> Tuple[bool, str]:
        """
        Insert a new student record.
        Returns (success, message).
        """
        required = ["student_id", "first_name", "last_name"]
        for field in required:
            if not data.get(field, "").strip():
                return False, f"{field.replace('_', ' ').title()} is required."

        # Check for duplicate student_id
        if self.get_student_by_student_id(data["student_id"]):
            return False, f"Student ID '{data['student_id']}' already exists."

        query = """
        INSERT INTO students (
            student_id, first_name, last_name, email, phone,
            date_of_birth, gender, address, enrollment_date,
            program, year_level, status
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """
        values = (
            data.get("student_id", "").strip(),
            data.get("first_name", "").strip(),
            data.get("last_name", "").strip(),
            data.get("email", "").strip() or None,
            data.get("phone", "").strip() or None,
            data.get("date_of_birth", "").strip() or None,
            data.get("gender", "").strip() or None,
            data.get("address", "").strip() or None,
            data.get("enrollment_date", "").strip() or None,
            data.get("program", "").strip() or None,
            data.get("year_level") or None,
            data.get("status", "Active").strip() or "Active",
        )

        try:
            cursor = self.conn.cursor()
            cursor.execute(query, values)
            self.conn.commit()
            return True, "Student added successfully."
        except sqlite3.IntegrityError as e:
            return False, f"Database error: {str(e)}"
        except Exception as e:
            return False, f"Unexpected error: {str(e)}"

    def update_student(self, record_id: int, data: Dict[str, Any]) -> Tuple[bool, str]:
        """Update an existing student by primary key id."""
        required = ["student_id", "first_name", "last_name"]
        for field in required:
            if not data.get(field, "").strip():
                return False, f"{field.replace('_', ' ').title()} is required."

        # Ensure student_id uniqueness (exclude current record)
        existing = self.get_student_by_student_id(data["student_id"])
        if existing and existing["id"] != record_id:
            return False, f"Student ID '{data['student_id']}' already exists."

        query = """
        UPDATE students SET
            student_id = ?,
            first_name = ?,
            last_name = ?,
            email = ?,
            phone = ?,
            date_of_birth = ?,
            gender = ?,
            address = ?,
            enrollment_date = ?,
            program = ?,
            year_level = ?,
            status = ?,
            updated_at = CURRENT_TIMESTAMP
        WHERE id = ?
        """
        values = (
            data.get("student_id", "").strip(),
            data.get("first_name", "").strip(),
            data.get("last_name", "").strip(),
            data.get("email", "").strip() or None,
            data.get("phone", "").strip() or None,
            data.get("date_of_birth", "").strip() or None,
            data.get("gender", "").strip() or None,
            data.get("address", "").strip() or None,
            data.get("enrollment_date", "").strip() or None,
            data.get("program", "").strip() or None,
            data.get("year_level") or None,
            data.get("status", "Active").strip() or "Active",
            record_id,
        )

        try:
            cursor = self.conn.cursor()
            cursor.execute(query, values)
            self.conn.commit()
            if cursor.rowcount == 0:
                return False, "Student not found."
            return True, "Student updated successfully."
        except Exception as e:
            return False, f"Error updating student: {str(e)}"

    def delete_student(self, record_id: int) -> Tuple[bool, str]:
        """Delete a student by primary key id."""
        try:
            cursor = self.conn.cursor()
            cursor.execute("DELETE FROM students WHERE id = ?", (record_id,))
            self.conn.commit()
            if cursor.rowcount == 0:
                return False, "Student not found."
            return True, "Student deleted successfully."
        except Exception as e:
            return False, f"Error deleting student: {str(e)}"

    def get_student_by_id(self, record_id: int) -> Optional[Dict[str, Any]]:
        """Fetch a single student by primary key."""
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM students WHERE id = ?", (record_id,))
        row = cursor.fetchone()
        return dict(row) if row else None

    def get_student_by_student_id(self, student_id: str) -> Optional[Dict[str, Any]]:
        """Fetch a student by their unique student_id."""
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM students WHERE student_id = ?", (student_id.strip(),))
        row = cursor.fetchone()
        return dict(row) if row else None

    def get_all_students(self) -> List[Dict[str, Any]]:
        """Return all students ordered by last_name, first_name."""
        cursor = self.conn.cursor()
        cursor.execute(
            "SELECT * FROM students ORDER BY last_name COLLATE NOCASE, first_name COLLATE NOCASE"
        )
        return [dict(row) for row in cursor.fetchall()]

    def search_students(self, keyword: str) -> List[Dict[str, Any]]:
        """
        Search students by student_id, first_name, last_name, email, or program.
        Case-insensitive partial match.
        """
        keyword = f"%{keyword.strip()}%"
        query = """
        SELECT * FROM students
        WHERE student_id LIKE ? COLLATE NOCASE
           OR first_name LIKE ? COLLATE NOCASE
           OR last_name LIKE ? COLLATE NOCASE
           OR email LIKE ? COLLATE NOCASE
           OR program LIKE ? COLLATE NOCASE
        ORDER BY last_name COLLATE NOCASE, first_name COLLATE NOCASE
        """
        cursor = self.conn.cursor()
        cursor.execute(query, (keyword, keyword, keyword, keyword, keyword))
        return [dict(row) for row in cursor.fetchall()]

    def get_statistics(self) -> Dict[str, Any]:
        """Return dashboard statistics."""
        cursor = self.conn.cursor()

        cursor.execute("SELECT COUNT(*) FROM students")
        total = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM students WHERE status = 'Active'")
        active = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM students WHERE status = 'Inactive'")
        inactive = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM students WHERE status = 'Graduated'")
        graduated = cursor.fetchone()[0]

        # Program distribution
        cursor.execute(
            """
            SELECT program, COUNT(*) as count
            FROM students
            WHERE program IS NOT NULL AND program != ''
            GROUP BY program
            ORDER BY count DESC
            LIMIT 5
            """
        )
        programs = [{"name": row[0], "count": row[1]} for row in cursor.fetchall()]

        # Year level distribution
        cursor.execute(
            """
            SELECT year_level, COUNT(*) as count
            FROM students
            WHERE year_level IS NOT NULL
            GROUP BY year_level
            ORDER BY year_level
            """
        )
        years = [{"year": row[0], "count": row[1]} for row in cursor.fetchall()]

        return {
            "total": total,
            "active": active,
            "inactive": inactive,
            "graduated": graduated,
            "programs": programs,
            "years": years,
        }

    def close(self) -> None:
        """Close the database connection."""
        if self.conn:
            self.conn.close()
            self.conn = None
