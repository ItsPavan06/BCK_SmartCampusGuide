# campus_data.py
# Updated using the BCA Campus Building & Facility Directory.
# Keep the dictionary structure expected by intent.py:
# keywords, response, destination, and type.

campus_data = {
    # =========================================================
    # BUILDINGS
    # =========================================================
    "BCA_BLOCK": {
        "keywords": ["bca block", "computer science block", "bca building"],
        "response": "The BCA Block has parking on the ground floor. The first floor has Staff Room 1, classrooms, the IoT Lab, PUC Lab and Computer Science (CS) Lab. The second floor has Staff Room 2 and classrooms. Koya Kutty Hall is behind the BCA Block, and the Boys' Hostel is beside Koya Kutty Hall.",
        "destination": "BCA Block",
        "type": "location"
    },
    "ADMIN_BLOCK": {
        "keywords": ["admin block", "administrative block", "administration block"],
        "response": "The Admin Block has the Student Service Centre and Help Desk on the ground floor; the Principal's Chamber, Scholarship Section and Fee Payment Section on the first floor; classrooms on the second floor; and classrooms, laboratories and Radio Kundapura on the third floor.",
        "destination": "Admin Block",
        "type": "location"
    },
    "B_COM_BLOCK": {
        "keywords": ["b com block", "bcom block", "commerce block", "b com building"],
        "response": "The B.Com Block is opposite the Admin Block. The ground floor has the PUC Principal's Chamber, girls' and boys' restrooms, Chemistry Department, Kannada Department, and Physics Department and Laboratory. The first floor has Mathematics, Statistics, History and Sociology. The second floor has Botany, Zoology, Psychology and Journalism. The third floor has Hindi on the right side and Sanskrit.",
        "destination": "B.Com Block",
        "type": "location"
    },
    "BBA_BLOCK": {
        "keywords": ["bba block", "bba building"],
        "response": "The BBA Block has R. N. Shetty Hall on the ground floor, the Library Department on the first floor and the Business Management Department on the second floor. The Boys' Indoor facility is behind the BBA Block.",
        "destination": "BBA Block",
        "type": "location"
    },
    "LIBRARY_BLOCK": {
        "keywords": ["library block", "library building"],
        "response": "The Library Block has the General Books Section on the ground floor, the Library Office and Laboratory on the first floor, and the Study Area on the second floor. The Girls' Indoor facility is behind the Library Block.",
        "destination": "Library Block",
        "type": "location"
    },

    # =========================================================
    # BCA BLOCK FACILITIES
    # =========================================================
    "BCA_STAFF_ROOM_1": {
        "keywords": ["staff room 1", "bca staff room", "bca staffroom", "staffroom one"],
        "response": "Staff Room 1 is on the first floor of the BCA Block.",
        "destination": "Staff Room 1",
        "type": "location"
    },
    "IOT_LAB": {
        "keywords": ["iot lab", "internet of things lab", "iot laboratory"],
        "response": "The IoT Lab is on the first floor of the BCA Block.",
        "destination": "IoT Lab",
        "type": "location"
    },
    "PUC_LAB": {
        "keywords": ["puc lab", "pre university lab"],
        "response": "The PUC Lab is on the first floor of the BCA Block.",
        "destination": "PUC Lab",
        "type": "location"
    },
    "CS_LAB": {
        "keywords": ["cs lab", "computer science lab", "computer lab", "computer laboratory"],
        "response": "The Computer Science (CS) Lab is on the first floor of the BCA Block.",
        "destination": "Computer Science (CS) Lab",
        "type": "location"
    },
    "BCA_STAFF_ROOM_2": {
        "keywords": ["staff room 2", "second staff room", "staffroom two"],
        "response": "Staff Room 2 is on the second floor of the BCA Block.",
        "destination": "Staff Room 2",
        "type": "location"
    },
    "PARKING": {
        "keywords": ["parking", "parking area", "vehicle parking", "bike parking", "car parking"],
        "response": "The parking area is on the ground floor of the BCA Block. The canteen is opposite the parking area.",
        "destination": "Parking",
        "type": "location"
    },

    # =========================================================
    # ADMIN BLOCK FACILITIES
    # =========================================================
    "STUDENT_SERVICE_CENTRE": {
        "keywords": ["student service centre", "student service center", "student care centre", "student care center", "student services"],
        "response": "The Student Service Centre is on the ground floor of the Admin Block.",
        "destination": "Student Service Centre",
        "type": "location"
    },
    "HELP_DESK": {
        "keywords": ["help desk", "helpdesk", "enquiry desk", "inquiry desk"],
        "response": "The Help Desk is on the ground floor of the Admin Block.",
        "destination": "Help Desk",
        "type": "location"
    },
    "PRINCIPAL_CHAMBER": {
        "keywords": ["principal", "principal office", "principal chamber", "principals chamber", "office of principal"],
        "response": "The Principal's Chamber is on the first floor of the Admin Block.",
        "destination": "Principal's Chamber",
        "type": "location"
    },
    "SCHOLARSHIP_SECTION": {
        "keywords": ["scholarship", "scholarship section", "scholarship office", "scholarship help"],
        "response": "The Scholarship Section is on the first floor of the Admin Block.",
        "destination": "Scholarship Section",
        "type": "location"
    },
    "FEE_PAYMENT_SECTION": {
        "keywords": ["fee payment", "fee payment section", "fees office", "pay fees", "fee counter"],
        "response": "The Fee Payment Section is on the first floor of the Admin Block.",
        "destination": "Fee Payment Section",
        "type": "location"
    },
    "RADIO_KUNDAPURA": {
        "keywords": ["radio kundapura", "radio station", "campus radio"],
        "response": "Radio Kundapura is on the third floor of the Admin Block.",
        "destination": "Radio Kundapura",
        "type": "location"
    },

    # =========================================================
    # B.COM BLOCK DEPARTMENTS AND FACILITIES
    # =========================================================
    "PUC_PRINCIPAL_CHAMBER": {
        "keywords": ["puc principal", "puc principal chamber", "puc principal office"],
        "response": "The PUC Principal's Chamber is on the ground floor of the B.Com Block.",
        "destination": "PUC Principal's Chamber",
        "type": "location"
    },
    "RESTROOMS": {
        "keywords": ["restroom", "restrooms", "toilet", "toilets", "washroom", "washrooms"],
        "response": "The girls' and boys' restrooms are on the ground floor of the B.Com Block.",
        "destination": "Restrooms",
        "type": "location"
    },
    "CHEMISTRY_DEPARTMENT": {
        "keywords": ["chemistry", "chemistry department", "chemistry lab", "chemistry laboratory"],
        "response": "The Chemistry Department is on the ground floor of the B.Com Block.",
        "destination": "Chemistry Department",
        "type": "location"
    },
    "KANNADA_DEPARTMENT": {
        "keywords": ["kannada", "kannada department"],
        "response": "The Kannada Department is on the ground floor of the B.Com Block.",
        "destination": "Kannada Department",
        "type": "location"
    },
    "PHYSICS_DEPARTMENT": {
        "keywords": ["physics", "physics department", "physics lab", "physics laboratory"],
        "response": "The Physics Department and Laboratory are on the ground floor of the B.Com Block.",
        "destination": "Physics Department and Laboratory",
        "type": "location"
    },
    "MATHEMATICS_DEPARTMENT": {
        "keywords": ["maths", "math", "mathematics", "maths department", "mathematics department", "room 215"],
        "response": "The Mathematics Department is on the first floor of the B.Com Block, near Room 215.",
        "destination": "Mathematics Department",
        "type": "location"
    },
    "STATISTICS_DEPARTMENT": {
        "keywords": ["statistics", "statistics department"],
        "response": "The Statistics Department is on the first floor of the B.Com Block, beside the Mathematics Department.",
        "destination": "Statistics Department",
        "type": "location"
    },
    "HISTORY_DEPARTMENT": {
        "keywords": ["history", "history department"],
        "response": "The History Department is on the first floor of the B.Com Block.",
        "destination": "History Department",
        "type": "location"
    },
    "SOCIOLOGY_DEPARTMENT": {
        "keywords": ["sociology", "sociology department"],
        "response": "The Sociology Department is on the first floor of the B.Com Block.",
        "destination": "Sociology Department",
        "type": "location"
    },
    "BOTANY_DEPARTMENT": {
        "keywords": ["botany", "botany department", "botany lab", "botany laboratory"],
        "response": "The Botany Department is on the second floor of the B.Com Block.",
        "destination": "Botany Department",
        "type": "location"
    },
    "ZOOLOGY_DEPARTMENT": {
        "keywords": ["zoology", "zoology department", "zoology lab", "zoology laboratory"],
        "response": "The Zoology Department is on the second floor of the B.Com Block.",
        "destination": "Zoology Department",
        "type": "location"
    },
    "PSYCHOLOGY_DEPARTMENT": {
        "keywords": ["psychology", "psychology department"],
        "response": "The Psychology Department is on the second floor of the B.Com Block.",
        "destination": "Psychology Department",
        "type": "location"
    },
    "JOURNALISM_DEPARTMENT": {
        "keywords": ["journalism", "journalism department"],
        "response": "The Journalism Department is on the second floor of the B.Com Block.",
        "destination": "Journalism Department",
        "type": "location"
    },
    "HINDI_DEPARTMENT": {
        "keywords": ["hindi", "hindi department"],
        "response": "The Hindi Department is on the third floor of the B.Com Block, on the right side.",
        "destination": "Hindi Department",
        "type": "location"
    },
    "SANSKRIT_DEPARTMENT": {
        "keywords": ["sanskrit", "sanskrit department"],
        "response": "The Sanskrit Department is on the third floor of the B.Com Block.",
        "destination": "Sanskrit Department",
        "type": "location"
    },

    # =========================================================
    # BBA BLOCK
    # =========================================================
    "RN_SHETTY_HALL": {
        "keywords": ["rn shetty hall", "r n shetty hall", "r.n. shetty hall", "shetty hall"],
        "response": "R. N. Shetty Hall is on the ground floor of the BBA Block.",
        "destination": "R. N. Shetty Hall",
        "type": "location"
    },
    "LIBRARY_DEPARTMENT": {
        "keywords": ["library department", "library department office"],
        "response": "The Library Department is on the first floor of the BBA Block.",
        "destination": "Library Department",
        "type": "location"
    },
    "BUSINESS_MANAGEMENT_DEPARTMENT": {
        "keywords": ["business management", "business management department", "bm department"],
        "response": "The Business Management Department is on the second floor of the BBA Block.",
        "destination": "Business Management Department",
        "type": "location"
    },

    # =========================================================
    # LIBRARY BLOCK
    # =========================================================
    "GENERAL_BOOKS_SECTION": {
        "keywords": ["general books", "general books section", "book section", "books section"],
        "response": "The General Books Section is on the ground floor of the Library Block.",
        "destination": "General Books Section",
        "type": "location"
    },
    "LIBRARY_OFFICE": {
        "keywords": ["library office", "librarian office", "library administration"],
        "response": "The Library Office is on the first floor of the Library Block.",
        "destination": "Library Office",
        "type": "location"
    },
    "LIBRARY_LABORATORY": {
        "keywords": ["library laboratory", "library lab"],
        "response": "The Laboratory is on the first floor of the Library Block.",
        "destination": "Library Laboratory",
        "type": "location"
    },
    "STUDY_AREA": {
        "keywords": ["study area", "study room", "reading room", "place to study", "quiet place to study"],
        "response": "The Study Area is on the second floor of the Library Block.",
        "destination": "Study Area",
        "type": "location"
    },

    # =========================================================
    # NEARBY FACILITIES
    # =========================================================
    "KOYA_KUTTY_HALL": {
        "keywords": ["koya kutty hall", "koya kutty"],
        "response": "Koya Kutty Hall is behind the BCA Block.",
        "destination": "Koya Kutty Hall",
        "type": "location"
    },
    "BOYS_HOSTEL": {
        "keywords": ["boys hostel", "boy hostel", "mens hostel"],
        "response": "The Boys' Hostel is beside Koya Kutty Hall. Koya Kutty Hall is behind the BCA Block.",
        "destination": "Boys' Hostel",
        "type": "location"
    },
    "CANTEEN": {
        "keywords": ["canteen", "food", "eat", "eating", "lunch", "hungry", "food court", "place to eat"],
        "response": "The Canteen is opposite the parking area.",
        "destination": "Canteen",
        "type": "location"
    },
    "BOYS_INDOOR": {
        "keywords": ["boys indoor", "boys indoor games", "boys games", "indoor games boys"],
        "response": "The Boys' Indoor facility is behind the BBA Block.",
        "destination": "Boys' Indoor",
        "type": "location"
    },
    "GIRLS_INDOOR": {
        "keywords": ["girls indoor", "girls indoor games", "girls games", "indoor games girls"],
        "response": "The Girls' Indoor facility is behind the Library Block.",
        "destination": "Girls' Indoor",
        "type": "location"
    },
    "GIRLS_HOSTEL": {
        "keywords": ["girls hostel", "girl hostel", "womens hostel"],
        "response": "The Girls' Hostel is beside the Girls' Indoor facility, behind the Library Block.",
        "destination": "Girls' Hostel",
        "type": "location"
    },
    "TEACHERS_QUARTERS": {
        "keywords": ["teachers quarters", "teacher quarters", "staff quarters", "teachers residence"],
        "response": "The Teachers' Quarters are beside the Girls' Hostel.",
        "destination": "Teachers' Quarters",
        "type": "location"
    },
    "ENGLISH_DEPARTMENT": {
        "keywords": ["english", "english department"],
        "response": "The English Department is between the BCA Block and the B.Com Block.",
        "destination": "English Department",
        "type": "location"
    },
    "OPEN_AREA": {
        "keywords": ["open area", "open space", "area behind b com block", "ground behind b com block"],
        "response": "The nearby open area is behind the B.Com Block, at ground-floor level.",
        "destination": "Open Area behind B.Com Block",
        "type": "location"
    },

    # =========================================================
    # EXISTING INFORMATION INTENTS (retained from the old file)
    # =========================================================
    "ADMISSION": {
        "keywords": ["admission", "admissions", "admission information", "admission process", "admission procedure", "apply for admission", "application", "how to apply", "where to apply"],
        "response": "Admission-related assistance is available at the Student Service Centre and Help Desk on the ground floor of the Admin Block. The directory does not specify admission office timings.",
        "destination": "Student Service Centre",
        "type": "information"
    },
    "LIBRARY_TIMING": {
        "keywords": ["library timing", "library timings", "library time", "library hours", "library opening time", "library closing time", "when does library open", "when does library close", "library schedule", "library working hours"],
        "response": "The supplied BCA Campus Building & Facility Directory does not specify library opening or closing hours. Please confirm the timings with the Library Office.",
        "destination": None,
        "type": "information"
    },
    "COLLEGE_OFFICE_HOURS": {
        "keywords": ["college office timing", "college office timings", "college office time", "college office hours", "office timing", "office timings", "office hours"],
        "response": "The supplied BCA Campus Building & Facility Directory does not specify office working hours.",
        "destination": None,
        "type": "information"
    },
    "COURSES": {
        "keywords": ["courses", "course", "courses offered", "courses available", "degree courses", "programs", "programmes", "what courses are offered", "what can i study"],
        "response": "The BCA Campus Building & Facility Directory does not list the courses offered by the college. Please contact the Student Service Centre for course information.",
        "destination": None,
        "type": "information"
    }
}
