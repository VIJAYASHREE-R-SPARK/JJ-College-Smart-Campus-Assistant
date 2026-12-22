# JJ College Smart Campus Assistant

A Python-based college information assistant developed for JJ College of Engineering and Technology.

The application helps students find information about college departments, campus facilities, laboratories, placement training, examinations, library timings, hostel rules, transport and more.

## Live Demo

## Application Screenshot

![JJ College Smart Campus Assistant](docs/image.png)

**Try the application:**  
https://jj-college-smart-campus-assistant.onrender.com/

*Note: The free hosting service may sleep when unused. The first visit can take about a minute.*

## Features

- Answers questions using college FAQ information.
- Displays the FAQ section used for each answer.
- Provides a fixed response when information is unavailable.
- Supports optional Google Gemini AI integration.
- Falls back to FAQ text when AI is unavailable.
- Includes a 300-character question limit.
- Includes request-rate limiting.
- Provides a Flask web interface.
- Includes a separate command-line chatbot.
- Provides a health-check endpoint.
- Supports English and Tamil questions and answers.
- Provides voice input using browser speech recognition.
- Offers optional spoken answers with Play and Stop controls.

## How It Works

1. A student enters a question through the web interface.
2. The Flask application receives the question.
3. The FAQ search identifies a relevant section.
4. Optional AI integration generates a short answer using the relevant FAQ information.
5. If AI is unavailable, the application displays the FAQ text.
6. If no relevant information is found, the application returns a fixed unknown response.

**Application flow:**

Browser → Flask → FAQ Search → Optional AI → Answer

## Technologies Used

- Python
- Flask
- HTML
- CSS
- Google Gemini API (optional)
- Requests
- Pytest
- Git and GitHub
- Render

## Project Structure

```text
college-faq-helper/
│
├── .github/
│
├── data/
│   └── faq.md
│
├── docs/
│   ├── ai-use.md
│   ├── design.md
│   ├── image.png
│   ├── intent.md
│   ├── operations.md
│   ├── requirements.md
│   ├── team.md
│   ├── test-report.md
│   └── units.md
│
├── static/
│   ├── app.js
│   ├── campus-mascot.png
│   └── style.css
│
├── templates/
│   └── index.html
│
├── tests/
│   ├── test_app.py
│   └── test_faq.py
│
├── .env.example
├── app.py
├── ai.py
├── faq.py
├── limiter.py
├── requirements.txt
├── rules_bot.py
├── service.py
└── README.md
```
## Run the Project Locally

### 1. Clone the repository

```bash
git clone https://github.com/VIJAYASHREE-R-SPARK/JJ-College-Smart-Campus-Assistant.git
```

### 2. Open the project folder

```bash
cd JJ-College-Smart-Campus-Assistant
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Start the application

```bash
python app.py
```

Open your browser:

```text
http://127.0.0.1:5000
```

## Optional AI Configuration

The application supports optional Google Gemini AI integration.

1. Copy `.env.example` to `.env`.
2. Add your own Gemini API key to the appropriate environment variable.
3. Restart the application.

**Security:** Never upload `.env` or API keys to GitHub.

The application can still provide FAQ-based answers when AI is unavailable.

## API Endpoints

| Endpoint | Purpose |
|---|---|
| `/` | Main chatbot webpage |
| `/api/ask` | Accepts questions through a JSON API |
| `/health` | Checks application health |

## Testing

Run the automated tests:

```bash
python -m pytest -q
```

Latest verified result:

**30 tests passed.**

The tests cover FAQ searching, API responses, input validation, AI fallback, unknown questions and request limits.

## Documentation

Additional project documentation is available in the `docs/` folder:

- Project requirements
- Project design
- Project intent
- Testing report
- Operations documentation
- AI usage log
- Team documentation

## Limitations

- The FAQ does not contain detailed information about every department.
- Word matching may select an incorrect section for unusual questions.
- AI-generated answers may require verification.
- The application cannot answer questions that are not covered by its FAQ.
- The request limit is shared by visitors.

## My Contribution

I developed this project as part of a guided AI project-building learning journey.

My work included developing the Flask application, maintaining college FAQ information, implementing FAQ search and optional AI integration, creating automated tests, documenting project requirements and operations, and testing the application.

I also worked on improving the application's reliability through FAQ fallback, input validation and error handling.

## AI Usage

AI tools were used for learning, code explanations, development guidance and documentation support.

The suggestions were reviewed against the project code and tested before being incorporated.

See [AI Usage Log](docs/ai-use.md).

**Project principle: AI proposes, people decide. We can explain every file we submit.**