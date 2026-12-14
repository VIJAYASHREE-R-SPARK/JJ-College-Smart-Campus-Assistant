# Requirements

## Functional Requirements

| ID | Requirement | Pass Test |
|---|---|---|
| R1 | A student can submit a question through the chatbot. Empty questions and questions longer than 300 characters must be rejected. | Submit an empty question and a 301-character question. Both should display an error message. |
| R2 | The chatbot answers questions using information from the college FAQ. | Ask "When does the library open?" The answer should come from the Library timings section. |
| R3 | Questions not covered by the FAQ must receive a fixed unknown response. | Ask "Who won yesterday's cricket match?" The chatbot should reply "I do not know. Please contact the office." |
| R4 | If the AI service is unavailable or the request limit is reached, the chatbot must display the matching FAQ text. | Make the AI service unavailable and ask a question covered by the FAQ. |
| R5 | The Gemini API key must remain private and must not be exposed in source code or GitHub. | Check the repository and confirm that the API key is not present. |
| R6 | The application must provide a health-check endpoint. | Open `/health` and confirm that it returns `{"status": "ok"}`. |

## User Stories

1. As a new student, I want quick answers about college facilities so that I can understand the campus easily.
2. As a parent, I want information about admissions and fees so that I can understand the college procedures.
3. As a college staff member, I want the chatbot to provide accurate FAQ-based answers so that students receive correct information.

## Approval

Approved by: Pending teacher approval

Date: Pending teacher approval