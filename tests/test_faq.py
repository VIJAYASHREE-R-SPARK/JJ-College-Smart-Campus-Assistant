from faq import load_sections, search

sections = load_sections()


def title_for(question):
    section = search(question, sections)
    return section["title"] if section else None


def test_faq_is_loaded():
    assert len(sections) >= 7


def test_library_timings():
    assert title_for("When does the library open?") == "Library Location and Timings"


def test_hall_ticket():
    assert title_for("How do I get my hall ticket?") == "Exam Hall Ticket"


def test_attendance():
    assert title_for("What attendance do I need?") == "Attendance Rule"


def test_unrelated_question():
    assert title_for("Who won the cricket match?") is None


def test_fee_payment():
    assert title_for("How do I pay my fee?") == "Fee Payment"


def test_drone_lab():
    assert title_for("Where is the Drone Lab?") == "Drone Lab"


def test_robotics_lab():
    assert title_for("What is available in the Robotics Lab?") == "Robotics Lab"


def test_tamil_library_question():
    assert title_for("நூலகம் எங்கே உள்ளது?") == "Library Location and Timings"


def test_tamil_attendance_question():
    assert title_for("வருகைப்பதிவு எவ்வளவு வேண்டும்?") == "Attendance Rule"


def test_tamil_hall_ticket_question():
    assert title_for("ஹால் டிக்கெட் எப்படி பெறுவது?") == "Exam Hall Ticket"


def test_tamil_drone_lab_question():
    assert title_for("ட்ரோன் ஆய்வகம் எங்கே உள்ளது?") == "Drone Lab"   


def test_tamil_bus_facilities_question():
    assert title_for("பேருந்து வசதி உள்ளதா?") == "College Bus Facilities" 


def test_tamil_canteen_question():
    assert title_for("கேண்டின் எங்கே உள்ளது") == "Cafeteria and Canteen"    