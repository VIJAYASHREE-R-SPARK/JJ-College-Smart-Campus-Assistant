# Operations

## Live Link
https://jj-college-smart-campus-assistant.onrender.com/

## Health Check
Open `/health` to verify that the application is running.

## Logs
Open the Render dashboard and select the Logs section.

## Secrets
Manage API keys and other secrets through Render Environment settings. Never commit `.env` or API keys to GitHub.

## Release Process
1. Make the required changes.
2. Run `python -m pytest -q`.
3. Commit the changes.
4. Push to GitHub.
5. Check the live application.

## Rollback
Use the following command to reverse the latest commit:

`git revert --no-edit HEAD`

Then push the revert commit to GitHub.

## Cost
The application uses Render's free plan. The service may sleep after inactivity.

## Feedback from Users
Record useful feedback and update the FAQ after verifying the information with the college.