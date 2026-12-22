import re
from pathlib import Path

FAQ_FILE = Path(__file__).parent / "data" / "faq.md"

# Common English words that do not identify a topic
SKIP = {
    "a", "an", "the", "is", "are", "am", "i", "do", "does", "can", "to",
    "of", "for", "in", "on", "at", "my", "me", "you", "your", "what",
    "when", "where", "how", "and", "or", "it", "be", "get", "will",
    "if", "need", "please", "college",
}

# Tamil words and phrases mapped to English FAQ keywords
TAMIL_WORDS = {
    # Departments and college blocks
    "துறைகள்": "departments",
    "துறை": "department",
    "முதலாம் ஆண்டு": "first year",
    "முதல் ஆண்டு": "first year",
    "அப்துல் கலாம்": "abdul kalam",
    "கணினி": "computing",
    "கம்ப்யூட்டர்": "computing",
    "ஆர்கேபி": "rkb",
    "நிர்வாகம்": "admin",
    "நிர்வாக கட்டிடம்": "admin block",
    "கட்டிடம்": "block",

    # College offices
    "முதல்வர்": "principal",
    "வேலைவாய்ப்பு": "placement",
    "வரவேற்பு": "reception",
    "தலைவர்": "chairman",
    "அலுவலகம்": "office",
    "அலுவலகங்கள்": "offices",

    # Examination
    "தேர்வு": "exam",
    "தேர்வுகள்": "exams",
    "தேர்வுத்துறை": "examination",
    "தேர்வு அலுவலகம்": "examination cell",
    "ஹால் டிக்கெட்": "hall ticket",
    "நுழைவுச்சீட்டு": "hall ticket",

    # Library
    "நூலகம்": "library",
    "புத்தகம்": "book",
    "புத்தகங்கள்": "books",
    "அபராதம்": "fine",
    "தாமதம்": "late",

    # Attendance
    "வருகைப்பதிவு": "attendance",
    "வருகை": "attendance",
    "சதவீதம்": "percent",

    # Transport and bus pass
    "பேருந்து அனுமதி": "bus pass",
    "பஸ் பாஸ்": "bus pass",
    "பேருந்து": "bus",
    "பஸ்": "bus",
    "போக்குவரத்து": "transport",
    "வழித்தடம்": "route",
    "பேருந்து வசதி": "bus facilities",

    # Hostel
    "விடுதி": "hostel",
    "ஹாஸ்டல்": "hostel",
    "பார்வையாளர்கள்": "visitors",
    "விருந்தினர்": "visitor",

    # Certificates and fees
    "சான்றிதழ்": "certificate",
    "போனஃபைடு": "bonafide",
    "கட்டணம்": "fee",
    "கட்டணங்கள்": "fees",
    "பணம் செலுத்த": "payment",
    "கடைசி தேதி": "last date",

    # Laboratories
    "ட்ரோன்": "drone",
    "ஆய்வகம்": "lab",
    "ஆய்வகங்கள்": "labs",
    "ரோபோ": "robot",
    "ரோபோட்டிக்ஸ்": "robotics",
    "கூகா": "kuka",
    "தொழில்துறை": "industrial",
    "வடிவமைப்பு": "design",
    "தயாரிப்பு": "product",
    "புதுமை": "innovative",
    "மனித உருவ": "humanoid",

    # Placement
    "வேலைவாய்ப்பு பயிற்சி": "placement training",
    "பயிற்சி": "training",
    "நிறுவனங்கள்": "companies",
    "நிறுவனம்": "company",

    # Cafeteria
    "உணவகம்": "cafeteria",
    "சிற்றுண்டிச்சாலை": "canteen",
    "கேண்டின்": "canteen",
    "உணவு": "food",
    "சிற்றுண்டி": "snacks",
    "பானங்கள்": "refreshments",

    # Gym
    "உடற்பயிற்சி": "gym",
    "உடற்பயிற்சி கூடம்": "gym",
    "உபகரணங்கள்": "equipment",

    # College hours
    "கல்லூரி நேரம்": "college hours",
    "வேலை நேரம்": "working hours",
    "தொடங்கும்": "starts",
    "முடியும்": "ends",
    "இடைவேளை": "break",
    "மதிய உணவு": "lunch",
}


def words(text):
    """Extract English words and recognize supported Tamil keywords."""
    found = set()

    for word in re.findall(r"[a-z0-9]+", text.lower()):
        if word in SKIP:
            continue

        if len(word) > 3 and word.endswith("s"):
            word = word[:-1]

        found.add(word)

    for tamil, english in TAMIL_WORDS.items():
        if tamil in text:
            found.update(english.split())

    return found


def load_sections(path=FAQ_FILE):
    sections = []

    for line in Path(path).read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            sections.append({"title": line[3:], "text": ""})

        elif sections and line.strip():
            old = sections[-1]["text"]
            sections[-1]["text"] = (old + " " + line).strip()

    return sections


def search(question, sections, minimum=2):
    """Return the best matching FAQ section, or None."""
    asked = words(question)
    best, best_score = None, 0

    for section in sections:
        in_title = len(asked & words(section["title"]))
        in_text = len(asked & words(section["text"]))

        score = 2 * in_title + in_text

# Give a stronger score to specific Tamil phrases
        if "பேருந்து வசதி" in question:
           if section["title"] == "College Bus Facilities":
               score += 5

        if score > best_score:
            best, best_score = section, score

    return best if best_score >= minimum else None