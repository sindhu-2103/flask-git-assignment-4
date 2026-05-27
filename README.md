# Flask Git Branching Assignment 4

This repository contains my completed Assignment 4 work for Git branching, merging, reset, rebase, and Flask feature development.

## Files Included

- `app.py` - Flask application with `/api`, `/todo`, `/submit`, and `/submittodoitem` routes
- `data/items.json` - JSON backend file used by the `/api` route
- `templates/form.html` - student form page
- `templates/todo.html` - To-Do frontend page
- `templates/success.html` - success page
- `requirements.txt` - Python package requirements
- `.env.example` - sample MongoDB Atlas environment variables
- `git_workflow_commands.txt` - Git commands used for branches, merges, reset, and rebase
- `Flask_Git_Assignment_4_Submission.md` - assignment explanation document
- `screenshots/` - screenshots for submission

## Run Flask Project

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
python app.py
```

Open:

```text
http://127.0.0.1:5000/api
http://127.0.0.1:5000/todo
```
