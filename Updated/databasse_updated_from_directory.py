import sqlite3
import os


# =========================================================
# DATABASE LOCATION
# =========================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE = os.path.join(BASE_DIR, "campus.db")


# =========================================================
# CREATE DATABASE AND TABLES
# =========================================================

def create_database():

    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    # -----------------------------------------------------
    # DEPARTMENTS
    # -----------------------------------------------------

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS departments (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        location TEXT,
        floor TEXT,
        details TEXT
    )
    """)

    # -----------------------------------------------------
    # LOCATIONS
    # -----------------------------------------------------

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS locations (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        location TEXT,
        details TEXT
    )
    """)

    # -----------------------------------------------------
    # OFFICES
    # -----------------------------------------------------

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS offices (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        location TEXT,
        floor TEXT,
        details TEXT
    )
    """)

    # -----------------------------------------------------
    # LIBRARY
    # -----------------------------------------------------

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS library (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        location TEXT,
        floor TEXT,
        weekday_timing TEXT,
        saturday_timing TEXT,
        sunday_timing TEXT,
        facilities TEXT
    )
    """)

    # -----------------------------------------------------
    # ADMISSIONS
    # -----------------------------------------------------

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS admissions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        location TEXT,
        timing TEXT,
        information TEXT
    )
    """)

    # -----------------------------------------------------
    # EMERGENCY
    # -----------------------------------------------------

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS emergency (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        service TEXT NOT NULL,
        contact TEXT,
        information TEXT
    )
    """)

    # -----------------------------------------------------
    # CAMPUS INFORMATION
    # -----------------------------------------------------

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS campus_info (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        information TEXT
    )
    """)

    # -----------------------------------------------------
    # SCHOLARSHIPS
    # -----------------------------------------------------

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS scholarships (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        eligibility TEXT,
        information TEXT
    )
    """)

    # -----------------------------------------------------
    # PLACEMENTS
    # -----------------------------------------------------

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS placements (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        company TEXT NOT NULL,
        program TEXT,
        course TEXT,
        year TEXT,
        students TEXT
    )
    """)

    connection.commit()
    connection.close()

    print("Database and tables created successfully!")


# =========================================================
# INSERT CAMPUS DATA
# =========================================================

def insert_campus_data():
    """Load the building and facility directory from imptochange.pdf.

    Existing emergency, scholarship, placement and campus-hour records are
    preserved because they are not covered by the new building directory.
    """
    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    # Replace only the directory-related records. This prevents duplicate
    # entries while preserving unrelated information in the database.
    for table in ("departments", "locations", "offices", "library", "admissions"):
        cursor.execute(f"DELETE FROM {table}")

    # Academic departments and their exact block/floor from the supplied PDF.
    departments = [
        ("BCA Department", "BCA Block", "1st Floor", "Staff Room 1; left side."),
        ("Chemistry Department", "B.Com Block", "Ground Floor", "Ground floor."),
        ("Kannada Department", "B.Com Block", "Ground Floor", "Ground floor."),
        ("Physics Department and Laboratory", "B.Com Block", "Ground Floor", "Ground floor."),
        ("Mathematics Department", "B.Com Block", "1st Floor", "Near Room 215."),
        ("Statistics Department", "B.Com Block", "1st Floor", "Beside the Mathematics Department."),
        ("History Department", "B.Com Block", "1st Floor", "First floor."),
        ("Sociology Department", "B.Com Block", "1st Floor", "First floor."),
        ("Botany Department", "B.Com Block", "2nd Floor", "Second floor."),
        ("Zoology Department", "B.Com Block", "2nd Floor", "Second floor."),
        ("Psychology Department", "B.Com Block", "2nd Floor", "Second floor."),
        ("Journalism Department", "B.Com Block", "2nd Floor", "Second floor."),
        ("Hindi Department", "B.Com Block", "3rd Floor", "Right side."),
        ("Sanskrit Department", "B.Com Block", "3rd Floor", "Third floor."),
        ("Library Department", "BBA Block", "1st Floor", "First floor."),
        ("Business Management Department", "BBA Block", "2nd Floor", "Second floor."),
        ("English Department", "Between BCA Block and B.Com Block", "Not specified", "Between the BCA Block and B.Com Block."),
    ]
    cursor.executemany(
        "INSERT INTO departments (name, location, floor, details) VALUES (?, ?, ?, ?)",
        departments,
    )

    # Labs, classrooms, staff rooms, halls, indoor facilities and nearby places.
    locations = [
        ("Parking Area", "BCA Block", "Ground Floor."),
        ("Staff Room 1", "BCA Block", "1st Floor."),
        ("Classrooms", "BCA Block", "1st and 2nd Floors."),
        ("IoT Lab", "BCA Block", "1st Floor."),
        ("PUC Lab", "BCA Block", "1st Floor."),
        ("Computer Science (CS) Lab", "BCA Block", "1st Floor."),
        ("Staff Room 2", "BCA Block", "2nd Floor."),
        ("Laboratories", "Admin Block", "3rd Floor."),
        ("Classrooms", "Admin Block", "2nd and 3rd Floors."),
        ("Girls' and Boys' Restrooms", "B.Com Block", "Ground Floor."),
        ("Classrooms", "B.Com Block", "Floor not specified in the directory."),
        ("PUC Principal's Chamber", "B.Com Block", "Ground Floor."),
        ("Open Area", "Behind B.Com Block", "Ground-floor area behind the B.Com Block."),
        ("R. N. Shetty Hall", "BBA Block", "Ground Floor."),
        ("Boys' Indoor", "Behind BBA Block", "Behind the BBA Block."),
        ("General Books Section", "Library Block", "Ground Floor."),
        ("Library Laboratory", "Library Block", "1st Floor."),
        ("Study Area", "Library Block", "2nd Floor."),
        ("Koya Kutty Hall", "Behind BCA Block", "Behind the BCA Block."),
        ("Boys' Hostel", "Beside Koya Kutty Hall", "Beside Koya Kutty Hall."),
        ("Canteen", "Opposite the Parking Area", "Opposite the parking area."),
        ("Girls' Indoor", "Behind Library Block", "Behind the Library Block."),
        ("Girls' Hostel", "Beside Girls' Indoor", "Beside the Girls' Indoor facility."),
        ("Teachers' Quarters", "Beside Girls' Hostel", "Beside the Girls' Hostel."),
        ("Radio Kundapura", "Admin Block", "3rd Floor."),
    ]
    cursor.executemany(
        "INSERT INTO locations (name, location, details) VALUES (?, ?, ?)",
        locations,
    )

    # Administrative/help counters and office facilities.
    offices = [
        ("Student Service Centre", "Admin Block", "Ground Floor", "Student service centre."),
        ("Help Desk", "Admin Block", "Ground Floor", "Help desk."),
        ("Principal's Chamber", "Admin Block", "1st Floor", "Principal's chamber."),
        ("Scholarship Section", "Admin Block", "1st Floor", "Scholarship section."),
        ("Fee Payment Section", "Admin Block", "1st Floor", "Fee payment section."),
        ("Library Office", "Library Block", "1st Floor", "Library office."),
        ("PUC Principal's Chamber", "B.Com Block", "Ground Floor", "PUC Principal's Chamber."),
    ]
    cursor.executemany(
        "INSERT INTO offices (name, location, floor, details) VALUES (?, ?, ?, ?)",
        offices,
    )

    # Library Block has three distinct levels in the supplied directory.
    cursor.execute(
        """INSERT INTO library
        (name, location, floor, weekday_timing, saturday_timing, sunday_timing, facilities)
        VALUES (?, ?, ?, ?, ?, ?, ?)""",
        (
            "Library Block", "Library Block", "Ground, 1st and 2nd Floors",
            "Not specified in the supplied directory",
            "Not specified in the supplied directory",
            "Not specified in the supplied directory",
            "Ground Floor: General Books Section; 1st Floor: Library Office and Laboratory; 2nd Floor: Study Area.",
        ),
    )

    connection.commit()
    connection.close()
    print("Campus building and facility directory updated successfully!")


# =========================================================
# ADD DATA
# =========================================================

def add_data(table, values):

    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    queries = {

        "departments": """
        INSERT INTO departments
        (name, location, floor, details)
        VALUES (?, ?, ?, ?)
        """,

        "locations": """
        INSERT INTO locations
        (name, location, details)
        VALUES (?, ?, ?)
        """,

        "offices": """
        INSERT INTO offices
        (name, location, floor, details)
        VALUES (?, ?, ?, ?)
        """,

        "library": """
        INSERT INTO library
        (name, location, floor, weekday_timing,
         saturday_timing, sunday_timing, facilities)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,

        "admissions": """
        INSERT INTO admissions
        (name, location, timing, information)
        VALUES (?, ?, ?, ?)
        """,

        "emergency": """
        INSERT INTO emergency
        (service, contact, information)
        VALUES (?, ?, ?)
        """,

        "campus_info": """
        INSERT INTO campus_info
        (name, information)
        VALUES (?, ?)
        """,

        "scholarships": """
        INSERT INTO scholarships
        (name, eligibility, information)
        VALUES (?, ?, ?)
        """,

        "placements": """
        INSERT INTO placements
        (company, program, course, year, students)
        VALUES (?, ?, ?, ?, ?)
        """
    }

    if table not in queries:
        print("Table not supported.")
        connection.close()
        return

    cursor.execute(queries[table], values)

    connection.commit()
    connection.close()

    print("Data added successfully!")


# =========================================================
# UPDATE DATA
# =========================================================

def update_data(table, record_id, values):

    columns = {

        "departments":
        "name=?, location=?, floor=?, details=?",

        "locations":
        "name=?, location=?, details=?",

        "offices":
        "name=?, location=?, floor=?, details=?",

        "library":
        """name=?, location=?, floor=?,
        weekday_timing=?, saturday_timing=?,
        sunday_timing=?, facilities=?""",

        "admissions":
        "name=?, location=?, timing=?, information=?",

        "emergency":
        "service=?, contact=?, information=?",

        "campus_info":
        "name=?, information=?",

        "scholarships":
        "name=?, eligibility=?, information=?",

        "placements":
        "company=?, program=?, course=?, year=?, students=?"
    }

    if table not in columns:
        print("Table not supported.")
        return

    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    query = f"""
    UPDATE {table}
    SET {columns[table]}
    WHERE id=?
    """

    cursor.execute(query, (*values, record_id))

    connection.commit()
    connection.close()

    print("Data updated successfully!")


# =========================================================
# DELETE DATA
# =========================================================

def delete_data(table, record_id):

    allowed_tables = [
        "departments",
        "locations",
        "offices",
        "library",
        "admissions",
        "emergency",
        "campus_info",
        "scholarships",
        "placements"
    ]

    if table not in allowed_tables:
        print("Table not supported.")
        return

    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    cursor.execute(
        f"DELETE FROM {table} WHERE id=?",
        (record_id,)
    )

    connection.commit()
    connection.close()

    print("Data deleted successfully!")


# =========================================================
# SEARCH DATA
# =========================================================

def search_data(keyword):

    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    cursor = connection.cursor()

    value = "%" + keyword + "%"
    results = []

    # Departments

    cursor.execute("""
    SELECT name, location, floor, details
    FROM departments
    WHERE name LIKE ?
       OR location LIKE ?
       OR floor LIKE ?
       OR details LIKE ?
    """, (value, value, value, value))

    for row in cursor.fetchall():

        results.append({
            "type": "department",
            "name": row["name"],
            "location": row["location"],
            "floor": row["floor"],
            "details": row["details"]
        })

    # Locations

    cursor.execute("""
    SELECT name, location, details
    FROM locations
    WHERE name LIKE ?
       OR location LIKE ?
       OR details LIKE ?
    """, (value, value, value))

    for row in cursor.fetchall():

        results.append({
            "type": "location",
            "name": row["name"],
            "location": row["location"],
            "details": row["details"]
        })

    # Offices

    cursor.execute("""
    SELECT name, location, floor, details
    FROM offices
    WHERE name LIKE ?
       OR location LIKE ?
       OR floor LIKE ?
       OR details LIKE ?
    """, (value, value, value, value))

    for row in cursor.fetchall():

        results.append({
            "type": "office",
            "name": row["name"],
            "location": row["location"],
            "floor": row["floor"],
            "details": row["details"]
        })

    # Library

    cursor.execute("""
    SELECT name, location, floor,
           weekday_timing,
           saturday_timing,
           sunday_timing,
           facilities
    FROM library
    WHERE name LIKE ?
       OR location LIKE ?
       OR floor LIKE ?
       OR weekday_timing LIKE ?
       OR saturday_timing LIKE ?
       OR sunday_timing LIKE ?
       OR facilities LIKE ?
    """, (
        value, value, value, value,
        value, value, value
    ))

    for row in cursor.fetchall():

        results.append({
            "type": "library",
            "name": row["name"],
            "location": row["location"],
            "floor": row["floor"],
            "weekday_timing": row["weekday_timing"],
            "saturday_timing": row["saturday_timing"],
            "sunday_timing": row["sunday_timing"],
            "facilities": row["facilities"]
        })

    # Admissions

    cursor.execute("""
    SELECT name, location, timing, information
    FROM admissions
    WHERE name LIKE ?
       OR location LIKE ?
       OR timing LIKE ?
       OR information LIKE ?
    """, (value, value, value, value))

    for row in cursor.fetchall():

        results.append({
            "type": "admission",
            "name": row["name"],
            "location": row["location"],
            "timing": row["timing"],
            "information": row["information"]
        })

    # Emergency

    cursor.execute("""
    SELECT service, contact, information
    FROM emergency
    WHERE service LIKE ?
       OR contact LIKE ?
       OR information LIKE ?
    """, (value, value, value))

    for row in cursor.fetchall():

        results.append({
            "type": "emergency",
            "service": row["service"],
            "contact": row["contact"],
            "information": row["information"]
        })

    # Campus Information

    cursor.execute("""
    SELECT name, information
    FROM campus_info
    WHERE name LIKE ?
       OR information LIKE ?
    """, (value, value))

    for row in cursor.fetchall():

        results.append({
            "type": "campus_info",
            "name": row["name"],
            "information": row["information"]
        })

    # Scholarships

    cursor.execute("""
    SELECT name, eligibility, information
    FROM scholarships
    WHERE name LIKE ?
       OR eligibility LIKE ?
       OR information LIKE ?
    """, (value, value, value))

    for row in cursor.fetchall():

        results.append({
            "type": "scholarship",
            "name": row["name"],
            "eligibility": row["eligibility"],
            "information": row["information"]
        })

    # Placements

    cursor.execute("""
    SELECT company, program, course, year, students
    FROM placements
    WHERE company LIKE ?
       OR program LIKE ?
       OR course LIKE ?
       OR year LIKE ?
       OR students LIKE ?
    """, (value, value, value, value, value))

    for row in cursor.fetchall():

        results.append({
            "type": "placement",
            "company": row["company"],
            "program": row["program"],
            "course": row["course"],
            "year": row["year"],
            "students": row["students"]
        })

    connection.close()

    return results


# =========================================================
# GET LOCATION
# =========================================================

def get_location(name):

    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    cursor = connection.cursor()

    value = "%" + name + "%"

    # Offices

    cursor.execute("""
    SELECT name, location, floor, details
    FROM offices
    WHERE name LIKE ?
       OR location LIKE ?
    LIMIT 1
    """, (value, value))

    row = cursor.fetchone()

    if row:
        connection.close()
        return dict(row)

    # Departments

    cursor.execute("""
    SELECT name, location, floor, details
    FROM departments
    WHERE name LIKE ?
       OR location LIKE ?
    LIMIT 1
    """, (value, value))

    row = cursor.fetchone()

    if row:
        connection.close()
        return dict(row)

    # Locations

    cursor.execute("""
    SELECT name, location, details
    FROM locations
    WHERE name LIKE ?
       OR location LIKE ?
    LIMIT 1
    """, (value, value))

    row = cursor.fetchone()

    if row:
        connection.close()
        return dict(row)

    # Admissions

    cursor.execute("""
    SELECT name, location, timing, information
    FROM admissions
    WHERE name LIKE ?
       OR location LIKE ?
    LIMIT 1
    """, (value, value))

    row = cursor.fetchone()

    if row:
        connection.close()
        return dict(row)

    # Library

    cursor.execute("""
    SELECT name, location, floor, facilities
    FROM library
    WHERE name LIKE ?
       OR location LIKE ?
    LIMIT 1
    """, (value, value))

    row = cursor.fetchone()

    connection.close()

    if row:
        return dict(row)

    return None


# =========================================================
# GET TIMING
# =========================================================

def get_timing(name):

    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    cursor = connection.cursor()

    value = "%" + name + "%"

    # Library

    cursor.execute("""
    SELECT name,
           weekday_timing,
           saturday_timing,
           sunday_timing
    FROM library
    WHERE name LIKE ?
       OR location LIKE ?
    LIMIT 1
    """, (value, value))

    row = cursor.fetchone()

    if row:

        connection.close()

        return {
            "name": row["name"],
            "Monday-Friday": row["weekday_timing"],
            "Saturday": row["saturday_timing"],
            "Sunday": row["sunday_timing"]
        }

    # Admissions

    cursor.execute("""
    SELECT name, timing, information
    FROM admissions
    WHERE name LIKE ?
       OR location LIKE ?
    LIMIT 1
    """, (value, value))

    row = cursor.fetchone()

    if row:

        connection.close()

        return {
            "name": row["name"],
            "timing": row["timing"],
            "information": row["information"]
        }

    # Campus Information

    cursor.execute("""
    SELECT name, information
    FROM campus_info
    WHERE name LIKE ?
       OR information LIKE ?
    """, (value, value))

    rows = cursor.fetchall()

    connection.close()

    return [dict(row) for row in rows]


# =========================================================
# MAIN
# =========================================================

if __name__ == "__main__":

    # Create missing tables and refresh the predefined campus records.
    # Existing database structure is preserved.

    create_database()

    insert_campus_data()

    print()
    print("Database setup completed!")
    print("campus.db is ready!")
    print("Database location:")
    print(DATABASE)