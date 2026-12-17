PREP & PLATE - ANDROID-FRIENDLY FULL TEST BUILD

Run on a computer:
1. Install Python 3 if needed.
2. Extract the ZIP and open a terminal inside the prep_plate_full folder.
3. Run: python server.py
4. Open http://localhost:8000 in a browser on that computer.

Android testing: Deploy this folder to a private HTTPS Python hosting service, or use a secure HTTPS tunnel to the local server. The server currently binds to localhost only for safety. Once hosted on HTTPS, open in Chrome on Android and use 'Add to Home screen' or 'Install app'. Do not expose the development server to the public internet without authentication, rate limiting, and deployment hardening.

Features:
- Home, recipes, live TheMealDB search, favorites, detailed recipes
- Servings scaling for simple leading quantities; review all adjusted amounts
- Weekly planner, grocery list, meal prep checklist, pantry
- Nutrition goals (automatic nutrient calculation NOT implemented)
- Manual recipe entry, website JSON-LD importer, JSON backup/restore
- PWA manifest and basic offline caching

Limitations:
- TheMealDB test API key 1 is for development/personal testing; check terms for distribution.
- The importer works for publicly accessible HTTPS pages containing schema.org Recipe JSON-LD; some sites block access or lack data.
- TikTok/Instagram links cannot automatically produce recipes in this build. Enter them manually for now.
- No cross-site internet search; search is TheMealDB only.
- Data stored in this browser only; export backups.
- Grocery quantities are not normalized across units; mixed fractions may need manual review.
- No verified nutrition computation; no invented values.
- No API key or subscription required for the basic recipe database.
