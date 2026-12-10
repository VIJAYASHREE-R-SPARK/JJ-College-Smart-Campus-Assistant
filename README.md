# JJ College Smart Campus Assistant

A Python-based college information assistant developed for JJ College of Engineering and Technology. It helps students find information about departments, campus facilities, laboratories, placement training, college timings and more.

## Features

- Answers questions using college FAQ information.
- Provides information about departments and campus facilities.
- Includes details about the Robotics Lab, Drone Lab and D2P Lab.
- Supports a basic command-line chatbot.
- Provides a Flask-based web interface.
- Uses optional AI integration to generate simple answers from relevant FAQ information.
- Falls back to the original FAQ answer if AI is unavailable.
- Provides a response when the requested information is not available.

## Technologies Used

- Python
- Flask
- HTML
- CSS
- Requests
- Google Gemini API (optional)
- Pytest

## Project Structure

```text
college-faq-helper/
│
├── data/
│   └── faq.md
│
├── docs/
├── static/
├── templates/
├── tests/
├── .github/
│
├── app.py
├── service.py
├── faq.py
├── ai.py
├── limiter.py
├── rules_bot.py
├── rules_bot_backup.py
├── faq_reader.py
│
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Run the Command-Line Chatbot

Activate your virtual environment and run:

```bash
python rules_bot.py
```

Type `help` to see available topics.

Type `bye` to exit.

## Run the Flask Web Application

Install the dependencies:

```bash
python -m pip install -r requirements.txt
```

Start the application:

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

## AI Configuration (Optional)

To enable AI-generated responses:

1. Copy `.env.example` to `.env`.
2. Add your Gemini API key to the `GEMINI_API_KEY` field.
3. Save the file and restart the application.

Never upload your actual `.env` file or API keys to GitHub.

The application can still provide FAQ-based answers when AI is unavailable.

## API Endpoints

- `/` – Main chatbot interface.
- `/api/ask` – Accepts questions through a JSON API.
- `/health` – Application health check.

## Run Tests

```bash
python -m pytest -q
```

## Project Objective

The objective is to make college-related information easily accessible to students through a simple and user-friendly chatbot.

## Developer

Developed as a Python learning and practical application project for JJ College of Engineering and Technology.