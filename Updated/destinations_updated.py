"""
destinations.py
---------------
Recognizes campus destinations from user queries.

Updated for the BCA Campus Building & Facility Directory:
- BCA Block
- Admin Block
- B.Com Block
- BBA Block
- Library Block
- Departments, rooms and nearby facilities

Canonical destination names are kept lowercase to match the existing
extract_destination() interface.
"""

import re
import difflib
from typing import Optional, Dict, List, Union, Tuple


# Canonical destination -> aliases users may say.
# Longer aliases are matched before shorter aliases.
COLLEGE_DESTINATIONS: Dict[str, List[str]] = {
    # ---------------------------------------------------------
    # BLOCKS
    # ---------------------------------------------------------
    "bca block": [
        "bca block", "bca building", "computer science block",
        "computer applications block"
    ],
    "admin block": [
        "admin block", "administrative block", "administration block",
        "admin building"
    ],
    "b.com block": [
        "b.com block", "b com block", "bcom block", "commerce block",
        "commerce building"
    ],
    "bba block": ["bba block", "bba building"],
    "library block": ["library block", "library building"],

    # ---------------------------------------------------------
    # BCA BLOCK
    # ---------------------------------------------------------
    "parking": [
        "parking", "parking area", "parking lot", "vehicle parking",
        "bike parking", "car parking", "bike stand"
    ],
    "staff room 1": [
        "staff room 1", "staffroom 1", "staff room one", "bca staff room",
        "staffroom one"
    ],
    "iot lab": [
        "iot lab", "iot laboratory", "internet of things lab",
        "internet of things laboratory"
    ],
    "puc lab": ["puc lab", "puc laboratory", "pre university lab"],
    "computer science lab": [
        "computer science lab", "cs lab", "computer lab",
        "computer laboratory", "computer science laboratory"
    ],
    "staff room 2": [
        "staff room 2", "staffroom 2", "staff room two", "second staff room"
    ],

    # ---------------------------------------------------------
    # ADMIN BLOCK
    # ---------------------------------------------------------
    "student service centre": [
        "student service centre", "student service center",
        "student services", "student care centre", "student care center"
    ],
    "help desk": ["help desk", "helpdesk", "enquiry desk", "inquiry desk"],
    "principal's chamber": [
        "principal's chamber", "principals chamber", "principal chamber",
        "principal's office", "principals office", "principal office",
        "principal", "principal cabin"
    ],
    "scholarship section": [
        "scholarship section", "scholarship office", "scholarship",
        "scholarship help"
    ],
    "fee payment section": [
        "fee payment section", "fee payment", "fees payment",
        "fee counter", "fees office", "pay fees", "pay fee"
    ],
    "radio kundapura": [
        "radio kundapura", "campus radio", "radio station"
    ],

    # ---------------------------------------------------------
    # B.COM BLOCK
    # ---------------------------------------------------------
    "puc principal's chamber": [
        "puc principal's chamber", "puc principals chamber",
        "puc principal chamber", "puc principal", "puc principal office"
    ],
    "restrooms": [
        "restrooms", "restroom", "toilets", "toilet",
        "washrooms", "washroom", "boys restroom", "girls restroom"
    ],
    "chemistry department": [
        "chemistry department", "chemistry", "chemistry lab",
        "chemistry laboratory"
    ],
    "kannada department": ["kannada department", "kannada"],
    "physics department": [
        "physics department", "physics", "physics lab",
        "physics laboratory"
    ],
    "mathematics department": [
        "mathematics department", "maths department",
        "math department", "mathematics", "maths", "math",
        "room 215"
    ],
    "statistics department": ["statistics department", "statistics"],
    "history department": ["history department", "history"],
    "sociology department": ["sociology department", "sociology"],
    "botany department": ["botany department", "botany"],
    "zoology department": ["zoology department", "zoology"],
    "psychology department": ["psychology department", "psychology"],
    "journalism department": ["journalism department", "journalism"],
    "hindi department": ["hindi department", "hindi"],
    "sanskrit department": ["sanskrit department", "sanskrit"],

    # ---------------------------------------------------------
    # BBA BLOCK
    # ---------------------------------------------------------
    "r. n. shetty hall": [
        "r. n. shetty hall", "r n shetty hall", "rn shetty hall",
        "r.n. shetty hall", "shetty hall"
    ],
    "library department": ["library department"],
    "business management department": [
        "business management department", "business management",
        "bm department"
    ],

    # ---------------------------------------------------------
    # LIBRARY BLOCK
    # ---------------------------------------------------------
    "general books section": [
        "general books section", "general books", "books section",
        "book section"
    ],
    "library office": ["library office", "librarian office"],
    "library laboratory": ["library laboratory", "library lab"],
    "study area": [
        "study area", "study room", "reading room",
        "place to study", "quiet place to study"
    ],

    # ---------------------------------------------------------
    # NEARBY FACILITIES
    # ---------------------------------------------------------
    "koya kutty hall": ["koya kutty hall", "koya kutty"],
    "boys' hostel": [
        "boys' hostel", "boys hostel", "boy hostel", "mens hostel",
        "men's hostel"
    ],
    "canteen": [
        "canteen", "cafeteria", "food court", "mess", "cafe",
        "snack bar", "eat", "eat food", "eat something", "get food",
        "have lunch", "have breakfast", "have snacks", "coffee",
        "tea", "hungry", "food", "snacks", "refreshments"
    ],
    "boys' indoor": [
        "boys' indoor", "boys indoor", "boys indoor facility",
        "boys indoor games", "boys games", "indoor games boys"
    ],
    "girls' indoor": [
        "girls' indoor", "girls indoor", "girls indoor facility",
        "girls indoor games", "girls games", "indoor games girls"
    ],
    "girls' hostel": [
        "girls' hostel", "girls hostel", "girl hostel",
        "womens hostel", "women's hostel"
    ],
    "teachers' quarters": [
        "teachers' quarters", "teachers quarters", "teacher quarters",
        "staff quarters", "teachers residence"
    ],
    "english department": ["english department", "english"],
    "open area behind b.com block": [
        "open area behind b.com block", "open area behind b com block",
        "open area behind bcom block", "open area", "open space"
    ],

    # ---------------------------------------------------------
    # RETAINED LEGACY DESTINATIONS
    # These may still be referenced by existing project modules.
    # ---------------------------------------------------------
    "auditorium": [
        "auditorium", "seminar hall", "audi", "main auditorium",
        "conference hall", "college event", "functions", "events",
        "cultural fest", "seminar"
    ],
    "sports complex": [
        "sports complex", "gym", "gymnasium", "playground",
        "cricket ground", "football ground", "badminton court",
        "play games", "play sports", "play", "workout", "exercise",
        "fitness"
    ],
    "hostel": ["hostel", "dormitory", "student residence", "dorm", "stay", "sleep"],
    "placement cell": [
        "placement cell", "training and placement cell", "tnp cell",
        "career center", "interview", "job placement", "campus drive",
        "placements"
    ],
}


def normalize_text(text: str) -> str:
    """Convert text to lowercase and normalize punctuation and spaces."""
    text = text.lower().replace("’", "'")
    text = re.sub(r"[^\w\s']", " ", text)
    return " ".join(text.split())


def _build_alias_mapping() -> Dict[str, str]:
    """Build a reverse map from aliases to canonical destination names."""
    mapping = {}
    for canonical, aliases in COLLEGE_DESTINATIONS.items():
        mapping[normalize_text(canonical)] = canonical
        for alias in aliases:
            mapping[normalize_text(alias)] = canonical
    return mapping


ALIAS_TO_CANONICAL = _build_alias_mapping()


def extract_all_destinations(query: str) -> List[str]:
    """
    Extract all unique destinations mentioned in a query, in order.
    Supports multi-destination queries and fuzzy matching for single words.
    """
    if not query:
        return []

    normalized_query = normalize_text(query)
    found_matches: List[Tuple[int, str]] = []
    matched_spans: List[Tuple[int, int]] = []

    # Exact matching: longest aliases first to avoid matching a short alias
    # inside a longer destination phrase.
    all_aliases = sorted(ALIAS_TO_CANONICAL.keys(), key=len, reverse=True)

    for alias in all_aliases:
        pattern = r"\b" + re.escape(alias) + r"\b"
        for match in re.finditer(pattern, normalized_query):
            start, end = match.span()
            overlaps = any(start < old_end and end > old_start
                           for old_start, old_end in matched_spans)
            if not overlaps:
                found_matches.append((start, ALIAS_TO_CANONICAL[alias]))
                matched_spans.append((start, end))

    # Fuzzy matching for unrecognized single words.
    single_word_aliases = [
        alias for alias in ALIAS_TO_CANONICAL if " " not in alias
    ]

    for word_match in re.finditer(r"\b\w+\b", normalized_query):
        word = word_match.group()
        word_start, word_end = word_match.span()

        if len(word) < 4:
            continue

        if any(word_start < end and word_end > start
               for start, end in matched_spans):
            continue

        close_matches = difflib.get_close_matches(
            word, single_word_aliases, n=1, cutoff=0.80
        )
        if close_matches:
            canonical = ALIAS_TO_CANONICAL[close_matches[0]]
            if not any(existing == canonical for _, existing in found_matches):
                found_matches.append((word_start, canonical))

    found_matches.sort(key=lambda item: item[0])

    ordered_destinations = []
    seen = set()
    for _, canonical in found_matches:
        if canonical not in seen:
            seen.add(canonical)
            ordered_destinations.append(canonical)

    return ordered_destinations


def extract_destination(query: str) -> Optional[Union[str, List[str]]]:
    """
    Return one canonical destination as a string, multiple as a list,
    or None when no destination is recognized.
    """
    destinations = extract_all_destinations(query)
    if not destinations:
        return None
    if len(destinations) == 1:
        return destinations[0]
    return destinations


def extract_origin_and_destination(
    query: str
) -> Tuple[Optional[str], Optional[Union[str, List[str]]]]:
    """
    Extract a starting point and destination(s) from phrases such as:
    'from canteen to IoT Lab' or
    'I am at BCA Block and want to go to Hindi Department'.
    """
    if not query:
        return None, None

    normalized = normalize_text(query)
    all_destinations = extract_all_destinations(query)
    if not all_destinations:
        return None, None

    origin_patterns = [
        r"\b(?:i am in|i'm in|i am at|i'm at|currently in|currently at|"
        r"standing in|standing at|from)\s+(.+?)\s+"
        r"(?:and|how|to|take|way|route|directions?|visit|go|reach|can)\b",
        r"\bfrom\s+(.+?)\s+to\b",
    ]

    detected_origin = None
    for pattern in origin_patterns:
        match = re.search(pattern, normalized)
        if match:
            origin_candidates = extract_all_destinations(match.group(1))
            if origin_candidates:
                detected_origin = origin_candidates[0]
                break

    if detected_origin and detected_origin in all_destinations:
        remaining = [
            destination for destination in all_destinations
            if destination != detected_origin
        ]
        if not remaining:
            return detected_origin, None
        if len(remaining) == 1:
            return detected_origin, remaining[0]
        return detected_origin, remaining

    if len(all_destinations) == 1:
        return None, all_destinations[0]
    return None, all_destinations


if __name__ == "__main__":
    test_queries = [
        "Where is the IoT Lab?",
        "How do I reach the Hindi Department?",
        "Where is Radio Kundapura?",
        "Take me from the canteen to the Chemistry Department",
        "Where are the girls hostel and teachers quarters?",
        "Where is the Business Management Department?",
    ]

    print("Smart Campus destination recognition test")
    print("-" * 45)
    for test_query in test_queries:
        print(f"Query: {test_query}")
        print(f"Destination: {extract_destination(test_query)}")
        print()
