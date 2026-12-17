# Prep & Plate: Deploy to Render (free test version)

## What is in this folder
- `index.html`: mobile app
- `server.py`: Python server and website recipe importer
- `manifest.json`, `sw.js`, `icon.svg`: installable web-app assets
- `render.yaml`: Render free web service configuration

## Steps
1. Create a GitHub account if needed. Create a **private** repository named `prep-and-plate`.
2. Upload the *contents* of this folder into the repository root, including `render.yaml`. Do not upload a ZIP as a single file.
3. Sign in to Render at https://dashboard.render.com.
4. Select **New > Blueprint**, connect GitHub and the repository, then review the Blueprint and select **Deploy Blueprint**. Confirm the plan says **Free**.
5. Wait for deployment to finish. Open the HTTPS `onrender.com` link that Render supplies.
6. On Android Chrome, visit the link and use the browser menu > **Add to Home screen** / **Install app** if offered.

## Important limitations
- This creates a **publicly reachable** app URL. A private GitHub repository does NOT make the deployed site private. Do not store sensitive information or assume the URL is secret. The prototype has no login.
- The app stores saved recipes and plans in each device's browser localStorage, not in Render. Back up from Settings > Export JSON backup.
- Render free web services sleep when idle, so initial loads may be delayed.
- TheMealDB recipe search requires internet and uses its free development test key. Website imports depend on the source's availability and structured data.
- Social-video AI extraction and verified nutrition calculations are not implemented.
- The importer intentionally blocks redirects and private addresses, and some recipe sites will not import.
- Render free filesystem storage is not durable. Do not add server-side data files and expect them to persist.
- The project is intended for personal testing, not a security-audited production deployment. Add authentication before sharing the link or storing private information.

## Alternative: Render manual Web Service
If you don't want a Blueprint, create a Python Web Service from the repository:
- Build command: `python -m compileall -q .`
- Start command: `python server.py`
- Environment variable `HOST`: `0.0.0.0`
- Plan: `Free`
Render supplies `PORT` automatically; the server reads it.
