frames = {
    "Location": {"opens": 8, "closes": 17, "accessible": True},
    "AcademicSpace": {"is_a": "Location", "quiet": True},
    "ServiceOffice": {"is_a": "Location", "quiet": True},
    "FoodSpace": {"is_a": "Location", "quiet": False},
    "Entrance": {"is_a": "Location", "opens": 0, "closes": 24, "quiet": False},
    "Library": {"is_a": "AcademicSpace", "seats": 120, "requires": "LibraryCard"},
    "ScienceLab": {"is_a": "AcademicSpace", "opens": 10, "requires": "LabCoat"},
    "AdminBlock": {"is_a": "ServiceOffice", "closes": 16},
    "StudentAffairs": {"is_a": "ServiceOffice", "closes": 11},
    "Cafeteria": {"is_a": "FoodSpace", "opens": 11, "closes": 20},
    "MainGate": {"is_a": "Entrance", "requires": "StudentID"},
}


def get_slot(frames, name, slot):
    while name is not None:
        frame = frames[name]
        if slot in frame:
            return frame[slot]
        name = frame.get("is_a")
    return None


if __name__ == "__main__":
    questions = [
        ("Library", "opens"),
        ("Library", "quiet"),
        ("Library", "seats"),
        ("ScienceLab", "opens"),
        ("ScienceLab", "closes"),
        ("StudentAffairs", "closes"),
        ("Cafeteria", "opens"),
        ("Cafeteria", "quiet"),
        ("MainGate", "closes"),
        ("MainGate", "seats"),
    ]
    for name, slot in questions:
        print(name + ", " + slot + ":", get_slot(frames, name, slot))
