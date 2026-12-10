from pathlib import Path

# ==========================================
# READ FAQ INFORMATION
# ==========================================

def read_faq(path):
    sections = []

    for line in Path(path).read_text(encoding="utf-8").splitlines():

        if line.startswith("## "):
            sections.append({
                "title": line[3:],
                "text": ""
            })

        elif sections and line.strip():
            old = sections[-1]["text"]
            sections[-1]["text"] = (old + " " + line).strip()

    return sections


# ==========================================
# LOAD FAQ DATA
# ==========================================

faq_sections = read_faq("data/faq.md")


# ==========================================
# KEYWORDS FOR QUESTION MATCHING
# ==========================================

keywords = {

    "Departments": [
        "department", "departments", "courses",
        "branches", "branch"
    ],

    "First Year Block": [
        "first year", "first-year",
        "freshers", "abdul kalam"
    ],

    "Computing Department Block": [
        "rkb", "computing block",
        "computing department"
    ],

    "Core Department Block": [
        "admin block", "core block",
        "core department"
    ],

    "College Offices": [
        "principal", "principal office",
        "reception", "chairman",
        "chairman office", "placement cell"
    ],

    "Examination Cell": [
        "exam", "examination",
        "exam cell", "hall ticket"
    ],

    "Library Location and Timings": [
        "library", "library location",
        "library timing", "library timings"
    ],

    "Library Fines": [
        "library fine", "late book",
        "lost book", "book fine"
    ],

    "Bus Pass": [
        "bus pass", "transport office"
    ],

    "Hostel Rules": [
        "hostel rules", "hostel timing",
        "visitor room"
    ],

    "Bonafide Certificate": [
        "bonafide", "certificate"
    ],

    "Fee Payment": [
        "fee", "fees", "fee payment",
        "semester fee", "accounts office"
    ],

    "Drone Lab": [
        "drone", "drones",
        "drone lab", "drone technology",
        "drone applications", "virtual practice",
        "virtual practices"
    ],

    "Robotics Lab": [
        "robotics", "robotics lab",
        "kuka", "kuka robot",
        "industrial robot", "industrial automation"
    ],

    "Placement Training": [
        "placement training",
        "placement preparation",
        "training batches",
        "faculty training"
    ],

    "Placement Companies": [
        "placement companies",
        "companies", "amazon",
        "google", "hcl", "tcs"
    ],

    "Design to Product Lab (D2P Lab)": [
        "d2p",
        "d2p lab",
        "design to product",
        "design to product lab",
        "humanoid robot",
        "humanoid robots",
        "innovative projects"
    ],

    "Cafeteria and Canteen": [
        "cafeteria",
        "canteen",
        "snacks",
        "refreshments",
        "food items",
        "juice",
        "juices",
        "chocolates"
    ],

    "Gym Facilities": [
        "gym",
        "gym facilities",
        "hostel gym"
    ],

    "College Working Hours": [
        "college timings",
        "college timing",
        "working hours",
        "college starts",
        "college ends",
        "opening time",
        "closing time"
    ],

    "College Bus Facilities": [
        "college bus",
        "bus facilities",
        "bus routes",
        "transport facilities",
        "bus service"
    ]
}


# ==========================================
# FIND FAQ ANSWER
# ==========================================

def find_answer(question):

    question = question.lower().strip()

    # Direct heading matching
    for section in faq_sections:

        title = section["title"].lower()

        if title in question:
            return section["text"]

    # Keyword matching
    for section in faq_sections:

        title = section["title"]

        if title in keywords:

            for word in keywords[title]:

                if word in question:
                    return section["text"]

    return None


# ==========================================
# CHATBOT START
# ==========================================

print("================================================")
print("   JJ COLLEGE OF ENGINEERING AND TECHNOLOGY")
print("          SMART CAMPUS ASSISTANT")
print("================================================")

print("Welcome! I can help you with college information.")
print("Type 'help' to see available topics.")
print("Type 'bye' to exit.")


# ==========================================
# MAIN CHAT LOOP
# ==========================================

while True:

    question = input("\nYou: ").lower().strip()

    # EXIT
    if question == "bye":

        print("Bot: Thank you for using JJ College Smart Campus Assistant!")
        print("Have a great day!")

        break

    # HELP
    elif question == "help":

        print("\nBot: I can help you with:")

        for section in faq_sections:
            print("-", section["title"])

    # EMPTY INPUT
    elif not question:

        print("Bot: Please enter a question.")

    # SEARCH ANSWER
    else:

        answer = find_answer(question)

        if answer:

            print("\nBot:", answer)

        else:

            print("\nBot: Sorry, I don't have that information yet.")
            print("Please contact the college reception.")