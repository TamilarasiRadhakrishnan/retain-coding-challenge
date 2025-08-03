# retain-coding-challenge
retain-coding-challenge
## Major Issues Found in Legacy Code
- All logic was inside one file (`app.py`)
- No input validation for user data
- Missing error handling for invalid/missing data
- Hard to maintain and test

## Changes Made
- Split logic into separate files: `models.py`, `db.py`, `routes.py`
- Added basic validation in `/users` POST route
- Used Blueprints to modularize routes
- Used `sqlite3.Row` for better data formatting
- Added proper HTTP status codes

## Tools Used
- ChatGPT for refactoring suggestions
- GitHub Codespaces for development

## Trade-offs / Assumptions
- Used in-memory SQLite for simplicity
- Did not implement user login or authentication

## With More Time
- Add proper schema validation
- Add password fields and hashing
- Add automated test cases (pytest)
- Use environment variables for DB path
