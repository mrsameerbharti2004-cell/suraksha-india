# SURAKSHA — India Safety & Support Portal

A responsive Flask website for an educational/public-awareness project. It includes searchable helplines, click-to-call links, women’s safety information, practical safety guides, and links to official resources.

## Run locally (Windows)

1. Install Python 3.10 or newer.
2. Extract this ZIP.
3. Open Command Prompt in the `suraksha_india` folder.
4. Run:

```bash
py -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

5. Open http://127.0.0.1:5000

## Deploy publicly with Render

1. Create a GitHub account at https://github.com/ and a Render account at https://render.com/.
2. Create a new GitHub repository named `suraksha-india`.
3. Upload all files and folders from this project to the repository (keep `app.py`, `requirements.txt`, `render.yaml`, `templates/`, and `static/` at the repository root).
4. In Render, choose **New + → Web Service**, connect your GitHub repository, and use:
   - Runtime: Python
   - Build command: `pip install -r requirements.txt`
   - Start command: `gunicorn app:app`
5. Choose an available plan and click **Deploy**. Render will provide a public `onrender.com` URL. Test it on a phone and another network.
6. If you update the site, push the changed files to GitHub; Render can redeploy from the repository.

A free hosting plan, if currently offered to your account, may sleep when idle and can take time to wake. Check Render’s current plan terms before the competition.

## Important before publishing

- This is an independent awareness project, NOT an official government website or emergency response service.
- Verify every helpline number, service scope, state availability and procedure with the relevant official authority immediately before presenting/publishing.
- 181 and 1091 availability/routing can vary by state. 112 is the national emergency number.
- Keep the emergency call link visible. Do not collect victims’ names, phone numbers, incident details, location or evidence on this website.
- Safety guides are general information, not legal or medical advice. Emergency care and immediate safety take priority.
- Add a visible date for your next verification of the information.