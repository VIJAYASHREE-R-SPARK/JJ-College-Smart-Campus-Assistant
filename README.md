# JJ College Smart Campus Assistant

A Python-based college information assistant developed for JJ College of Engineering and Technology. It helps students find information about departments, campus facilities, laboratories, placement training, college timings and more.


## Live Demo

Try the deployed application here:

https://jj-college-smart-campus-assistant.onrender.com/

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
â”‚
â”œâ”€â”€ data/
â”‚   â””â”€â”€ faq.md
â”‚
â”œâ”€â”€ docs/
â”œâ”€â”€ static/
â”œâ”€â”€ templates/
â”œâ”€â”€ tests/
â”œâ”€â”€ .github/
â”‚
â”œâ”€â”€ app.py
â”œâ”€â”€ service.py
â”œâ”€â”€ faq.py
â”œâ”€â”€ ai.py
â”œâ”€â”€ limiter.py
â”œâ”€â”€ rules_bot.py
â”œâ”€â”€ rules_bot_backup.py
â”œâ”€â”€ faq_reader.py
â”‚
â”œâ”€â”€ requirements.txt
â”œâ”€â”€ .env.example
â”œâ”€â”€ .gitignore
â””â”€â”€ README.md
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

- `/` â€“ Main chatbot interface.
- `/api/ask` â€“ Accepts questions through a JSON API.
- `/health` â€“ Application health check.

## Run Tests

```bash
python -m pytest -q
```

## Project Objective

The objective is to make college-related information easily accessible to students through a simple and user-friendly chatbot.

## Developer

Developed as a Python learning and practical application project for JJ College of Engineering and Technology.
