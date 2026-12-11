"""
Optional script to populate the database with sample students for demo purposes.
Run once: python seed_data.py
"""

from database import Database


SAMPLE_STUDENTS = [
    {
        "student_id": "STU2024001",
        "first_name": "Amira",
        "last_name": "Ben Ali",
        "email": "amira.benali@email.com",
        "phone": "+216 20 123 456",
        "date_of_birth": "2003-05-12",
        "gender": "Female",
        "address": "15 Rue de la Liberté, Tunis",
        "enrollment_date": "2022-09-15",
        "program": "Computer Science",
        "year_level": 3,
        "status": "Active",
    },
    {
        "student_id": "STU2024002",
        "first_name": "Youssef",
        "last_name": "Trabelsi",
        "email": "youssef.t@email.com",
        "phone": "+216 98 765 432",
        "date_of_birth": "2002-11-03",
        "gender": "Male",
        "address": "42 Avenue Habib Bourguiba, Sousse",
        "enrollment_date": "2021-09-10",
        "program": "Electrical Engineering",
        "year_level": 4,
        "status": "Active",
    },
    {
        "student_id": "STU2024003",
        "first_name": "Sarra",
        "last_name": "Mansouri",
        "email": "sarra.m@email.com",
        "phone": "+216 22 334 455",
        "date_of_birth": "2004-02-28",
        "gender": "Female",
        "address": "8 Rue Ibn Khaldoun, Sfax",
        "enrollment_date": "2023-09-01",
        "program": "Business Administration",
        "year_level": 2,
        "status": "Active",
    },
    {
        "student_id": "STU2023008",
        "first_name": "Karim",
        "last_name": "Gharbi",
        "email": "karim.gharbi@email.com",
        "phone": "+216 55 112 233",
        "date_of_birth": "2001-07-19",
        "gender": "Male",
        "address": "3 Cité Olympique, Tunis",
        "enrollment_date": "2020-09-14",
        "program": "Computer Science",
        "year_level": 5,
        "status": "Graduated",
    },
    {
        "student_id": "STU2024010",
        "first_name": "Nour",
        "last_name": "Hamdi",
        "email": "nour.hamdi@email.com",
        "phone": "+216 27 889 900",
        "date_of_birth": "2003-09-08",
        "gender": "Female",
        "address": "21 Rue de Marseille, Tunis",
        "enrollment_date": "2022-09-15",
        "program": "Medicine",
        "year_level": 3,
        "status": "Active",
    },
    {
        "student_id": "STU2022015",
        "first_name": "Mehdi",
        "last_name": "Jebali",
        "email": "mehdi.j@email.com",
        "phone": "+216 90 445 566",
        "date_of_birth": "2000-12-25",
        "gender": "Male",
        "address": "17 Avenue de la République, Monastir",
        "enrollment_date": "2019-09-12",
        "program": "Mechanical Engineering",
        "year_level": 6,
        "status": "Inactive",
    },
]


def seed():
    db = Database()
    print("Seeding sample students...")
    added = 0
    for student in SAMPLE_STUDENTS:
        success, msg = db.add_student(student)
        if success:
            print(f"  ✓ {student['student_id']} – {student['first_name']} {student['last_name']}")
            added += 1
        else:
            print(f"  ✗ {student['student_id']}: {msg}")
    db.close()
    print(f"\nDone. {added} student(s) added.")


if __name__ == "__main__":
    seed()
