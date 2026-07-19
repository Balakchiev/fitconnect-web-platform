# fitconnect-web-platform
# FitConnect Web Platform

A web platform for [brief description of what FitConnect does].

## Tech Stack
- Python / Django
- [any other packages, e.g. PostgreSQL, Bootstrap, etc.]

## Getting Started

Clone the repo and set up your environment:

git clone https://github.com/Balakchiev/fitconnect-web-platform.git
cd fitconnect-web-platform
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver

## Project Structure
- `core/` - main app logic (models, views, tests)
- `templates/` - shared HTML templates
- `fitconnect/` - Django project settings

## Branching & Workflow
- Branch naming: `feature/<ticket-key>-short-description`
- Open a PR into `main`
- Request at least one review before merging

## Team Board
- Jira: [link to your board]