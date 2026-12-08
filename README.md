# AgriConnect

AgriConnect is a Flask application for farmers to publish product listings and look up their listings by mobile number.

## Run locally

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000. Local product data and uploaded images are stored outside the source files and are excluded from Git.

## Deploy on Render

1. Push this repository to GitHub and connect the repository to Render.
2. In Render, choose **New +** > **Blueprint**, then select this repository. Render will use `render.yaml` to configure the web service and persistent disk.
3. Wait for the deployment to finish and open the `onrender.com` URL shown for the service.

The Blueprint uses a Starter web service and a 1 GB persistent disk so product records and uploaded images survive deploys. Render charges for these resources. The app has no user accounts or moderation, and product lookup uses a mobile number; avoid publishing real personal data until appropriate privacy and abuse protections are in place.

## Repository

https://github.com/justinbosco192-creator/Agriconnect-project
