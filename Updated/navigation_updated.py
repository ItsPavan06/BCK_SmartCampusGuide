"""
navigation.py
-------------
Campus route calculation and destination directions.

Updated to recognize the BCA Campus Building & Facility Directory.
IMPORTANT:
The supplied directory gives building/floor/department locations, but does
not provide a complete outdoor path map or measured distances. The existing
campus path graph below is retained as a provisional graph. Verify its
connections, distances and turn instructions against the real campus before
using it for robot movement.

For rooms/departments inside a building, this module routes to the parent
building and adds the directory's floor/location description. It does not
invent indoor corridors or distances.
"""

from typing import Dict, List, Optional, Tuple, Any, Union
import math
import re

DEFAULT_KIOSK_LOCATION = "admin_block"


# ---------------------------------------------------------------------
# Directory destinations: canonical ID -> display name, parent building,
# directory location description, aliases.
# The floor descriptions below follow the campus directory information
# previously supplied in this project.
# ---------------------------------------------------------------------

CAMPUS_LOCATIONS: Dict[str, Dict[str, Any]] = {
    "main_gate": {
        "name": "Main Entrance Gate", "block": "Entrance",
        "parent": "main_gate", "detail": "Main entrance gate.",
        "aliases": ["main gate", "gate", "entrance", "main entrance"]
    },

    "bca_block": {
        "name": "BCA Block", "block": "BCA Block",
        "parent": "bca_block", "detail": "BCA Block.",
        "aliases": ["bca block", "bca building", "computer science block",
                    "computer applications block", "bca"]
    },
    "admin_block": {
        "name": "Admin Block", "block": "Admin Block",
        "parent": "admin_block", "detail": "Admin Block.",
        "aliases": ["admin block", "administrative block",
                    "administration block", "admin building", "admin office"]
    },
    "b_com_block": {
        "name": "B.Com Block", "block": "B.Com Block",
        "parent": "b_com_block", "detail": "B.Com Block.",
        "aliases": ["b.com block", "b com block", "bcom block",
                    "commerce block", "commerce building"]
    },
    "bba_block": {
        "name": "BBA Block", "block": "BBA Block",
        "parent": "bba_block", "detail": "BBA Block.",
        "aliases": ["bba block", "bba building"]
    },
    "library_block": {
        "name": "Library Block", "block": "Library Block",
        "parent": "library_block", "detail": "Library Block.",
        "aliases": ["library block", "library building"]
    },

    # BCA Block
    "parking": {
        "name": "Parking", "block": "BCA Block - Ground Floor",
        "parent": "bca_block", "detail": "Ground floor of the BCA Block.",
        "aliases": ["parking", "parking area", "parking lot",
                    "vehicle parking", "bike parking", "car parking",
                    "bike stand"]
    },
    "staff_room_1": {
        "name": "Staff Room 1", "block": "BCA Block - First Floor",
        "parent": "bca_block", "detail": "First floor of the BCA Block.",
        "aliases": ["staff room 1", "staffroom 1", "staff room one",
                    "bca staff room", "staffroom one"]
    },
    "iot_lab": {
        "name": "IoT Lab", "block": "BCA Block - First Floor",
        "parent": "bca_block", "detail": "First floor of the BCA Block.",
        "aliases": ["iot lab", "iot laboratory",
                    "internet of things lab", "internet of things laboratory"]
    },
    "puc_lab": {
        "name": "PUC Lab", "block": "BCA Block - First Floor",
        "parent": "bca_block", "detail": "First floor of the BCA Block.",
        "aliases": ["puc lab", "puc laboratory", "pre university lab"]
    },
    "computer_science_lab": {
        "name": "Computer Science (CS) Lab",
        "block": "BCA Block - First Floor", "parent": "bca_block",
        "detail": "First floor of the BCA Block.",
        "aliases": ["cs lab", "computer science lab", "computer lab",
                    "computer laboratory", "computer science laboratory"]
    },
    "staff_room_2": {
        "name": "Staff Room 2", "block": "BCA Block - Second Floor",
        "parent": "bca_block", "detail": "Second floor of the BCA Block.",
        "aliases": ["staff room 2", "staffroom 2", "staff room two",
                    "second staff room"]
    },

    # Admin Block
    "student_service_centre": {
        "name": "Student Service Centre",
        "block": "Admin Block - Ground Floor", "parent": "admin_block",
        "detail": "Ground floor of the Admin Block.",
        "aliases": ["student service centre", "student service center",
                    "student services", "student care centre",
                    "student care center"]
    },
    "help_desk": {
        "name": "Help Desk", "block": "Admin Block - Ground Floor",
        "parent": "admin_block", "detail": "Ground floor of the Admin Block.",
        "aliases": ["help desk", "helpdesk", "enquiry desk", "inquiry desk"]
    },
    "principal_chamber": {
        "name": "Principal's Chamber",
        "block": "Admin Block - First Floor", "parent": "admin_block",
        "detail": "First floor of the Admin Block.",
        "aliases": ["principal", "principal chamber", "principals chamber",
                    "principal office", "principal's office",
                    "office of principal"]
    },
    "scholarship_section": {
        "name": "Scholarship Section",
        "block": "Admin Block - First Floor", "parent": "admin_block",
        "detail": "First floor of the Admin Block.",
        "aliases": ["scholarship", "scholarship section",
                    "scholarship office", "scholarship help"]
    },
    "fee_payment_section": {
        "name": "Fee Payment Section",
        "block": "Admin Block - First Floor", "parent": "admin_block",
        "detail": "First floor of the Admin Block.",
        "aliases": ["fee payment", "fee payment section", "fees office",
                    "pay fees", "fee counter"]
    },
    "radio_kundapura": {
        "name": "Radio Kundapura",
        "block": "Admin Block - Third Floor", "parent": "admin_block",
        "detail": "Third floor of the Admin Block.",
        "aliases": ["radio kundapura", "radio station", "campus radio"]
    },

    # B.Com Block
    "puc_principal_chamber": {
        "name": "PUC Principal's Chamber",
        "block": "B.Com Block - Ground Floor", "parent": "b_com_block",
        "detail": "Ground floor of the B.Com Block.",
        "aliases": ["puc principal", "puc principal chamber",
                    "puc principals chamber", "puc principal office"]
    },
    "restrooms": {
        "name": "Girls' and Boys' Restrooms",
        "block": "B.Com Block - Ground Floor", "parent": "b_com_block",
        "detail": "Ground floor of the B.Com Block.",
        "aliases": ["restroom", "restrooms", "toilet", "toilets",
                    "washroom", "washrooms"]
    },
    "chemistry_department": {
        "name": "Chemistry Department",
        "block": "B.Com Block - Ground Floor", "parent": "b_com_block",
        "detail": "Ground floor of the B.Com Block.",
        "aliases": ["chemistry", "chemistry department", "chemistry lab",
                    "chemistry laboratory"]
    },
    "kannada_department": {
        "name": "Kannada Department",
        "block": "B.Com Block - Ground Floor", "parent": "b_com_block",
        "detail": "Ground floor of the B.Com Block.",
        "aliases": ["kannada", "kannada department"]
    },
    "physics_department": {
        "name": "Physics Department and Laboratory",
        "block": "B.Com Block - Ground Floor", "parent": "b_com_block",
        "detail": "Ground floor of the B.Com Block.",
        "aliases": ["physics", "physics department", "physics lab",
                    "physics laboratory"]
    },
    "mathematics_department": {
        "name": "Mathematics Department",
        "block": "B.Com Block - First Floor", "parent": "b_com_block",
        "detail": "First floor of the B.Com Block.",
        "aliases": ["maths", "math", "mathematics", "maths department",
                    "mathematics department", "room 215"]
    },
    "statistics_department": {
        "name": "Statistics Department",
        "block": "B.Com Block - First Floor", "parent": "b_com_block",
        "detail": "First floor of the B.Com Block.",
        "aliases": ["statistics", "statistics department"]
    },
    "history_department": {
        "name": "History Department",
        "block": "B.Com Block - First Floor", "parent": "b_com_block",
        "detail": "First floor of the B.Com Block.",
        "aliases": ["history", "history department"]
    },
    "sociology_department": {
        "name": "Sociology Department",
        "block": "B.Com Block - First Floor", "parent": "b_com_block",
        "detail": "First floor of the B.Com Block.",
        "aliases": ["sociology", "sociology department"]
    },
    "botany_department": {
        "name": "Botany Department",
        "block": "B.Com Block - Second Floor", "parent": "b_com_block",
        "detail": "Second floor of the B.Com Block.",
        "aliases": ["botany", "botany department", "botany lab"]
    },
    "zoology_department": {
        "name": "Zoology Department",
        "block": "B.Com Block - Second Floor", "parent": "b_com_block",
        "detail": "Second floor of the B.Com Block.",
        "aliases": ["zoology", "zoology department", "zoology lab"]
    },
    "psychology_department": {
        "name": "Psychology Department",
        "block": "B.Com Block - Second Floor", "parent": "b_com_block",
        "detail": "Second floor of the B.Com Block.",
        "aliases": ["psychology", "psychology department"]
    },
    "journalism_department": {
        "name": "Journalism Department",
        "block": "B.Com Block - Second Floor", "parent": "b_com_block",
        "detail": "Second floor of the B.Com Block.",
        "aliases": ["journalism", "journalism department"]
    },
    "hindi_department": {
        "name": "Hindi Department",
        "block": "B.Com Block - Third Floor",
        "parent": "b_com_block",
        "detail": "Third floor, right side of the B.Com Block.",
        "aliases": ["hindi", "hindi department"]
    },
    "sanskrit_department": {
        "name": "Sanskrit Department",
        "block": "B.Com Block - Third Floor", "parent": "b_com_block",
        "detail": "Third floor of the B.Com Block.",
        "aliases": ["sanskrit", "sanskrit department"]
    },

    # BBA Block
    "rn_shetty_hall": {
        "name": "R. N. Shetty Hall",
        "block": "BBA Block - Ground Floor", "parent": "bba_block",
        "detail": "Ground floor of the BBA Block.",
        "aliases": ["rn shetty hall", "r n shetty hall",
                    "r.n. shetty hall", "shetty hall"]
    },
    "library_department": {
        "name": "Library Department",
        "block": "BBA Block - First Floor", "parent": "bba_block",
        "detail": "First floor of the BBA Block.",
        "aliases": ["library department"]
    },
    "business_management_department": {
        "name": "Business Management Department",
        "block": "BBA Block - Second Floor", "parent": "bba_block",
        "detail": "Second floor of the BBA Block.",
        "aliases": ["business management", "business management department",
                    "bm department"]
    },

    # Library Block
    "general_books_section": {
        "name": "General Books Section",
        "block": "Library Block - Ground Floor", "parent": "library_block",
        "detail": "Ground floor of the Library Block.",
        "aliases": ["general books", "general books section", "book section"]
    },
    "library_office": {
        "name": "Library Office", "block": "Library Block - First Floor",
        "parent": "library_block", "detail": "First floor of the Library Block.",
        "aliases": ["library office", "librarian office"]
    },
    "library_laboratory": {
        "name": "Library Laboratory",
        "block": "Library Block - First Floor", "parent": "library_block",
        "detail": "First floor of the Library Block.",
        "aliases": ["library laboratory", "library lab"]
    },
    "study_area": {
        "name": "Study Area", "block": "Library Block - Second Floor",
        "parent": "library_block", "detail": "Second floor of the Library Block.",
        "aliases": ["study area", "study room", "reading room"]
    },

    # Nearby campus facilities
    "koya_kutty_hall": {
        "name": "Koya Kutty Hall", "block": "Behind BCA Block",
        "parent": "bca_block", "detail": "Behind the BCA Block.",
        "aliases": ["koya kutty hall", "koya kutty"]
    },
    "boys_hostel": {
        "name": "Boys' Hostel", "block": "Beside Koya Kutty Hall",
        "parent": "bca_block",
        "detail": "Beside Koya Kutty Hall, behind the BCA Block.",
        "aliases": ["boys hostel", "boys' hostel", "boy hostel", "mens hostel"]
    },
    "canteen": {
        "name": "Canteen", "block": "Opposite the Parking Area",
        "parent": "parking", "detail": "Opposite the parking area.",
        "aliases": ["canteen", "cafeteria", "food court", "mess"]
    },
    "boys_indoor": {
        "name": "Boys' Indoor", "block": "Behind BBA Block",
        "parent": "bba_block", "detail": "Behind the BBA Block.",
        "aliases": ["boys indoor", "boys' indoor", "boys indoor games"]
    },
    "girls_indoor": {
        "name": "Girls' Indoor", "block": "Behind Library Block",
        "parent": "library_block", "detail": "Behind the Library Block.",
        "aliases": ["girls indoor", "girls' indoor", "girls indoor games"]
    },
    "girls_hostel": {
        "name": "Girls' Hostel", "block": "Beside Girls' Indoor",
        "parent": "library_block",
        "detail": "Beside the Girls' Indoor facility, behind the Library Block.",
        "aliases": ["girls hostel", "girls' hostel", "girl hostel",
                    "womens hostel"]
    },
    "teachers_quarters": {
        "name": "Teachers' Quarters", "block": "Beside Girls' Hostel",
        "parent": "library_block", "detail": "Beside the Girls' Hostel.",
        "aliases": ["teachers quarters", "teachers' quarters",
                    "teacher quarters", "staff quarters"]
    },
    "english_department": {
        "name": "English Department", "block": "Between BCA and B.Com Blocks",
        "parent": "bca_block",
        "detail": "Between the BCA Block and the B.Com Block.",
        "aliases": ["english", "english department"]
    },
    "open_area": {
        "name": "Open Area behind B.Com Block",
        "block": "Behind B.Com Block", "parent": "b_com_block",
        "detail": "Behind the B.Com Block.",
        "aliases": ["open area", "open space", "open area behind b com block",
                    "open area behind b.com block"]
    },

    # Retained legacy destinations for compatibility with other modules.
    # Their positions are not specified in the supplied directory.
    "auditorium": {
        "name": "Main Auditorium", "block": "Location needs verification",
        "parent": None, "detail": "Its location is not specified in the new directory.",
        "aliases": ["auditorium", "audi", "seminar hall", "conference hall"]
    },
    "sports_complex": {
        "name": "Sports Complex & Ground", "block": "Location needs verification",
        "parent": None, "detail": "Its location is not specified in the new directory.",
        "aliases": ["sports complex", "gym", "playground", "sports ground"]
    },
    "placement_cell": {
        "name": "Training & Placement Cell", "block": "Location needs verification",
        "parent": None, "detail": "Its location is not specified in the new directory.",
        "aliases": ["placement cell", "tnp cell", "career center",
                    "training and placement cell"]
    },
}


# ---------------------------------------------------------------------
# Provisional outdoor graph.
# These are retained from the original navigation.py and have NOT been
# verified by the supplied directory. Replace with measured campus paths.
# ---------------------------------------------------------------------

CAMPUS_GRAPH_EDGES = [
    ("main_gate", "b_com_block", 50,
     "Walk along the main paved avenue towards the B.Com Block."),
    ("main_gate", "admin_block", 40,
     "Walk from the main entrance towards the Admin Block."),
    ("main_gate", "parking", 30,
     "Walk from the entrance towards the parking area."),
    ("b_com_block", "bca_block", 60,
     "Continue along the campus path towards the BCA Block."),
    ("b_com_block", "auditorium", 70,
     "Follow the campus path towards the Main Auditorium."),
    ("bca_block", "library_block", 20,
     "Follow the campus path towards the Library Block."),
    ("bca_block", "bba_block", 45,
     "Follow the campus path towards the BBA Block."),
    ("admin_block", "b_com_block", 25,
     "Walk from the Admin Block towards the B.Com Block."),
]


def _build_adjacency_matrix() -> Dict[str, List[Tuple[str, int, str]]]:
    """Build an undirected adjacency list from the provisional graph."""
    graph_nodes = {
        node
        for edge in CAMPUS_GRAPH_EDGES
        for node in edge[:2]
    }
    adjacency = {node: [] for node in graph_nodes}
    for u, v, distance, instruction in CAMPUS_GRAPH_EDGES:
        adjacency[u].append((v, distance, instruction))
        adjacency[v].append((u, distance, instruction))
    return adjacency


ADJACENCY_GRAPH = _build_adjacency_matrix()


def _normalize(text: str) -> str:
    text = str(text).lower().replace("’", "'")
    text = re.sub(r"[^a-z0-9']+", " ", text)
    return " ".join(text.split())


def resolve_location_id(
    location_query: Union[str, List[str]]
) -> Optional[Union[str, List[str]]]:
    """Resolve a destination name or alias to its canonical ID."""
    if not location_query:
        return None

    if isinstance(location_query, list):
        results = []
        for item in location_query:
            resolved = resolve_location_id(item)
            if isinstance(resolved, str) and resolved not in results:
                results.append(resolved)
            elif isinstance(resolved, list):
                for entry in resolved:
                    if entry not in results:
                        results.append(entry)
        return results or None

    query = _normalize(location_query)

    if query in CAMPUS_LOCATIONS:
        return query

    # Longest alias first avoids matching a short alias inside a phrase.
    aliases = []
    for location_id, info in CAMPUS_LOCATIONS.items():
        for alias in info["aliases"] + [info["name"]]:
            aliases.append((_normalize(alias), location_id))
    aliases.sort(key=lambda item: len(item[0]), reverse=True)

    for alias, location_id in aliases:
        if alias and re.search(r"\b" + re.escape(alias) + r"\b", query):
            return location_id

    return None


def _route_node(location_id: str) -> Optional[str]:
    """Return the outdoor graph node for a destination."""
    info = CAMPUS_LOCATIONS[location_id]
    parent = info.get("parent")
    if parent in ADJACENCY_GRAPH:
        return parent
    if location_id in ADJACENCY_GRAPH:
        return location_id
    return None


def calculate_shortest_path(
    start_id: str, dest_id: str
) -> Tuple[List[str], int, List[str]]:
    """Calculate a shortest route over the provisional outdoor graph."""
    if start_id not in ADJACENCY_GRAPH or dest_id not in ADJACENCY_GRAPH:
        return [], 0, []

    if start_id == dest_id:
        return [start_id], 0, [
            f"You are already at {CAMPUS_LOCATIONS[start_id]['name']}."
        ]

    distances = {node: float("inf") for node in ADJACENCY_GRAPH}
    previous = {node: None for node in ADJACENCY_GRAPH}
    edge_descriptions = {}

    for u, v, distance, description in CAMPUS_GRAPH_EDGES:
        edge_descriptions[(u, v)] = description
        edge_descriptions[(v, u)] = description

    distances[start_id] = 0
    unvisited = set(ADJACENCY_GRAPH)

    while unvisited:
        current = min(unvisited, key=lambda node: distances[node])
        if distances[current] == float("inf"):
            break
        if current == dest_id:
            break

        unvisited.remove(current)
        for neighbor, weight, _ in ADJACENCY_GRAPH[current]:
            if neighbor in unvisited:
                candidate = distances[current] + weight
                if candidate < distances[neighbor]:
                    distances[neighbor] = candidate
                    previous[neighbor] = current

    if distances[dest_id] == float("inf"):
        return [], 0, []

    path = []
    current = dest_id
    while current is not None:
        path.append(current)
        current = previous[current]
    path.reverse()

    instructions = []
    for index in range(len(path) - 1):
        u, v = path[index], path[index + 1]
        instructions.append(
            f"Step {index + 1}: "
            f"{edge_descriptions.get((u, v), f'Walk to {CAMPUS_LOCATIONS[v]["name"]}.')}"
        )

    return path, int(distances[dest_id]), instructions


def _make_destination_steps(destination_id: str) -> List[str]:
    """Add the building/floor detail from the campus directory."""
    info = CAMPUS_LOCATIONS[destination_id]
    if destination_id == info.get("parent"):
        return [f"Your destination is {info['name']}."]

    return [
        f"After reaching {CAMPUS_LOCATIONS[info['parent']]['name']}, "
        f"find {info['name']}.",
        f"Directory location: {info['detail']}"
    ]


def get_directions(
    destination_query: Union[str, List[str]],
    start_location_query: Optional[str] = None
) -> Dict[str, Any]:
    """
    Main navigation API.

    Returns success only when an outdoor graph route exists. Indoor floor
    directions are given as directory descriptions, not fabricated paths.
    """
    resolved_dest = resolve_location_id(destination_query)
    start_resolved = resolve_location_id(
        start_location_query or DEFAULT_KIOSK_LOCATION
    )

    if isinstance(start_resolved, list):
        start_resolved = start_resolved[0] if start_resolved else None

    if not start_resolved:
        start_resolved = DEFAULT_KIOSK_LOCATION

    if not resolved_dest:
        return {
            "status": "error",
            "message": f"Destination '{destination_query}' was not recognized.",
            "destination": destination_query,
            "directions_text": f"Sorry, I could not find '{destination_query}' in the campus directory."
        }

    destinations = resolved_dest if isinstance(resolved_dest, list) else [resolved_dest]
    start_node = _route_node(start_resolved)

    if not start_node:
        return {
            "status": "error",
            "message": "The starting location is not connected to the current campus route graph.",
            "destination": destination_query,
            "directions_text": "I recognize the starting location, but its route needs to be added to the campus map."
        }

    all_steps = []
    total_distance = 0
    current_node = start_node
    destination_names = []

    for leg_number, destination_id in enumerate(destinations, start=1):
        destination_info = CAMPUS_LOCATIONS[destination_id]
        route_node = _route_node(destination_id)

        if not route_node:
            return {
                "status": "error",
                "message": f"A verified route to {destination_info['name']} is not available in the current graph.",
                "destination": destination_info["name"],
                "directions_text": (
                    f"I can identify {destination_info['name']}, but its outdoor route "
                    "has not been added to the campus map yet."
                )
            }

        path, distance, route_steps = calculate_shortest_path(
            current_node, route_node
        )
        if not path:
            return {
                "status": "error",
                "message": f"No route is present between {current_node} and {route_node}.",
                "destination": destination_info["name"],
                "directions_text": (
                    f"I recognize {destination_info['name']}, but no connected "
                    "route is currently available from your starting point."
                )
            }

        all_steps.append(f"--- Leg {leg_number}: To {destination_info['name']} ---")
        all_steps.extend(route_steps)
        all_steps.extend(_make_destination_steps(destination_id))
        total_distance += distance
        destination_names.append(destination_info["name"])
        current_node = route_node

    estimated_time = math.ceil(total_distance / 70) if total_distance else 0
    start_name = CAMPUS_LOCATIONS[start_node]["name"]

    if len(destinations) == 1:
        destination_id = destinations[0]
        info = CAMPUS_LOCATIONS[destination_id]
        summary = (
            f"Route to {info['name']}: starting from {start_name}. "
            f"The provisional outdoor route distance is approximately "
            f"{total_distance} metres. {info['detail']} "
            + " ".join(step for step in all_steps if not step.startswith("---"))
        )
        return {
            "status": "success",
            "destination_id": destination_id,
            "destination_name": info["name"],
            "location_block": info["block"],
            "start_name": start_name,
            "total_distance_meters": total_distance,
            "estimated_time_minutes": estimated_time,
            "steps": all_steps,
            "directions_text": summary,
            "route_graph_status": "provisional_unverified"
        }

    summary = (
        f"Multi-stop route from {start_name} to "
        f"{' and '.join(destination_names)}. "
        f"Provisional outdoor distance: approximately {total_distance} metres. "
        + " ".join(step for step in all_steps if not step.startswith("---"))
    )
    return {
        "status": "success",
        "destination_id": destinations,
        "destination_name": destination_names,
        "start_name": start_name,
        "total_distance_meters": total_distance,
        "estimated_time_minutes": estimated_time,
        "steps": all_steps,
        "directions_text": summary,
        "route_graph_status": "provisional_unverified"
    }


if __name__ == "__main__":
    test_queries = [
        "iot lab",
        "Hindi Department",
        "Radio Kundapura",
        "Chemistry Department",
        "Business Management Department",
        "Study Area",
        "Canteen",
    ]

    print("Smart Campus Navigation Module Test")
    print("-" * 45)
    for query in test_queries:
        result = get_directions(query)
        print(f"\nQuery: {query}")
        print("Status:", result["status"])
        print("Destination:", result.get("destination_name"))
        print("Directions:", result["directions_text"])
