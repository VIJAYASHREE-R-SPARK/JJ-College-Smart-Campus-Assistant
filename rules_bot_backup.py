print("================================================")
print("   JJ COLLEGE OF ENGINEERING AND TECHNOLOGY")
print("          SMART CAMPUS ASSISTANT")
print("================================================")
print("Welcome! I can help you with college information.")
print("Type 'help' to see available topics.")
print("Type 'bye' to exit.")

while True:

    question = input("\nYou: ").lower().strip()

    # Exit
    if question == "bye":
        print("Bot: Thank you for using JJ College Smart Campus Assistant!")
        print("Have a great day!")
        break

    # Help
    elif question == "help":
        print("\nBot: I can help you with:")
        print("1. College information")
        print("2. Departments")
        print("3. First year block")
        print("4. Computing department block")
        print("5. Core department block")
        print("6. College offices")
        print("7. Examination cell")
        print("8. Library")
        print("9. Drone and Robotics labs")
        print("10. Placement training")
        print("11. Placement companies")

    # College information
    elif "college" in question:
        print("Bot: Welcome to JJ College of Engineering and Technology!")
        print("I am your Smart Campus Assistant.")

    # Departments
    elif "department" in question or "courses" in question:
        print("Bot: Our college has the following departments:")
        print("1. Information Technology (IT)")
        print("2. Computer Science and Engineering (CSE)")
        print("3. Artificial Intelligence and Data Science (AIDS)")
        print("4. Cyber Security")
        print("5. Electrical and Electronics Engineering (EEE)")
        print("6. Electronics and Communication Engineering (ECE)")
        print("7. Mechanical Engineering")
        print("8. Civil Engineering")
        print("9. Aeronautical Engineering")

    # First year block
    elif "first year" in question or "abdul kalam" in question:
        print("Bot: The separate block for first-year students")
        print("is named Abdul Kalam Block.")

    # Computing department block
    elif "rkb" in question or "computing block" in question:
        print("Bot: RKB Block is the Computing Department Block.")
        print("It serves the computing departments.")

    # Core department block
    elif "admin block" in question or "core block" in question:
        print("Bot: Admin Block is the Core Department Block.")
        print("The main college offices are also located here.")

    # Examination cell
    elif "exam" in question or "examination cell" in question:
        print("Bot: The Examination Cell is located on the")
        print("first floor of Admin Block.")

    # Placement training - specific conditions first
    elif "placement training" in question or "placement preparation" in question:
        print("Bot: Our college provides placement training")
        print("based on students' skills and training needs.")
        print("Students are divided into different batches.")
        print("Experienced faculty members guide students")
        print("to improve their placement skills.")

    # Placement companies
    elif "placement companies" in question or "companies" in question:
        print("Bot: Students are prepared for recruitment")
        print("opportunities in reputed companies such as:")
        print("- Amazon")
        print("- Google")
        print("- HCL")
        print("- TCS")
        print("And many other companies.")

    # Placement cell
    elif "placement" in question:
        print("Bot: The Placement Cell is located on the")
        print("ground floor of Admin Block.")
        print("It provides placement training and career guidance.")

    # Principal office
    elif "principal" in question:
        print("Bot: The Principal Office is located on the")
        print("ground floor of Admin Block.")

    # Reception
    elif "reception" in question:
        print("Bot: The Reception is located on the")
        print("ground floor of Admin Block.")

    # Chairman office
    elif "chairman" in question:
        print("Bot: The Chairman Office is located on the")
        print("ground floor of Admin Block.")

    # Library
    elif "library" in question:
        print("Bot: The Library is located on the ground")
        print("floor of Admin Block.")

    # Drone lab
    elif "drone" in question:
        print("Bot: The Drone Lab is located on the ground floor.")

    # Robotics lab
    elif "robotics" in question:
        print("Bot: The Robotics Lab is located on the ground floor.")

    # General laboratory information
    elif "lab" in question:
        print("Bot: Our college has Drone and Robotics Labs.")
        print("Both are located on the ground floor.")

    # Unknown questions
    else:
        print("Bot: Sorry, I don't have that information yet.")
        print("Please contact the college reception.")