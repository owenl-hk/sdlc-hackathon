# No Strong Feelings

**Your next tech role, mapped out.**

Upload your CV, choose the role you want, and get a personal step-by-step plan built from what employers are asking for right now. The plan shows:

- **Which skills employers want** for your target role, in your city and worldwide
- **Which of those you already have**, and which are worth learning next
- **A phased plan** (6, 12 or 24 months) of courses, certificates, projects, open-source work and communities, fitted to your budget, your available time and how you like to learn
- **When and how to update your CV**: at the end of each phase, which section to change, which keywords to add, and how to describe your new work
- **Progress tracking**: tick items off as you go (saved in your browser), and save the whole plan as a PDF

The app works with no API keys at all. It then uses its built-in job market and learning data. Add keys to get live job listings, live course search, and AI-written plans.

---

## Contents

1. [What you need](#1-what-you-need)
2. [Get the code](#2-get-the-code)
3. [Get your API keys (optional but recommended)](#3-get-your-api-keys-optional-but-recommended)
4. [Configure the app](#4-configure-the-app)
5. [Option A: run with Docker (easiest)](#5-option-a-run-with-docker-easiest)
6. [Option B: run without Docker](#6-option-b-run-without-docker)
7. [Use the app](#7-use-the-app)
8. [Check that everything works](#8-check-that-everything-works)
9. [Troubleshooting](#9-troubleshooting)
10. [Project structure](#10-project-structure)
11. [Customising roles, locations and data](#11-customising-roles-locations-and-data)

---

## 1. What you need

| Tool | Version | Needed for | Download |
|---|---|---|---|
| **Docker Desktop** | any recent | Option A | https://www.docker.com/products/docker-desktop/ |
| **Python** | 3.11 or newer | Option B | https://www.python.org/downloads/ (on Windows, tick **"Add python.exe to PATH"** during install) |
| **Node.js** | 20 or newer (LTS) | Option B | https://nodejs.org/ |
| **Git** | any | Getting the code (optional) | https://git-scm.com/downloads |

Pick **one** option: Docker (Option A), or Python + Node.js (Option B).

To check what's installed, open a terminal (on Windows, PowerShell) and run:

```powershell
docker --version
python --version
node --version
```

---

## 2. Get the code

**With Git:**

```powershell
git clone <your-repo-url> no-strong-feelings
cd no-strong-feelings
```

**Without Git:** download the project as a ZIP, extract it, and open a terminal in the extracted folder. It should contain `backend/`, `frontend/`, `docker-compose.yml` and this `README.md`.

---

## 3. Get your API keys (optional but recommended)

Without any keys the app runs fully on built-in data. Each key you add switches one part to live data.

| Key | What it adds | How to get it | Free tier |
|---|---|---|---|
| **AI model key** (one of: Anthropic, OpenAI, Google Gemini, Groq) | Smarter CV reading, skill analysis and plans written for you | See below | Varies; Gemini and Groq have free tiers |
| **SerpApi** | Live job listings from Google Jobs (covers LinkedIn, Indeed, Glassdoor and more), worldwide | Sign up at https://serpapi.com/users/sign_up, then copy the key from https://serpapi.com/manage-api-key | ~100 searches/month |
| **Adzuna** | More live job listings (UK, US, most of Europe, India, Australia and more) | Register at https://developer.adzuna.com/signup, then copy your **App ID** and **App Key** | Yes |
| **Tavily** | Live search for up-to-date courses, certifications and events | Sign up at https://app.tavily.com/, then copy the key from the dashboard | ~1,000 searches/month |

**AI model keys (pick one):**

| Provider | Get a key | `LLM_MODEL` value to use |
|---|---|---|
| Anthropic (Claude) | https://console.anthropic.com/settings/keys | `anthropic:claude-sonnet-5-5` |
| OpenAI | https://platform.openai.com/api-keys | `openai:gpt-5` |
| Google Gemini | https://aistudio.google.com/app/apikey | `google-gla:gemini-2.5-flash` |
| Groq | https://console.groq.com/keys | `groq:llama-3.3-70b-versatile` |

> If you were given a key through an OpenAI-compatible gateway or proxy, use the `openai:` provider and also set `OPENAI_BASE_URL` to the gateway URL.

---

## 4. Configure the app

1. Go into the `backend` folder.
2. Copy `.env.example` to a new file called `.env`:

   ```powershell
   cd backend
   Copy-Item .env.example .env
   ```
   (macOS/Linux: `cp .env.example .env`)

3. Open `backend/.env` in any text editor and fill in what you have. Example using Gemini, SerpApi and Tavily:

   ```ini
   LLM_MODEL=google-gla:gemini-2.5-flash
   GEMINI_API_KEY=your-gemini-key
   SERPAPI_API_KEY=your-serpapi-key
   TAVILY_API_KEY=your-tavily-key
   ADZUNA_APP_ID=
   ADZUNA_APP_KEY=
   DEMO_OFFLINE=false
   ```

4. Leave anything you don't have blank. That part falls back to built-in data automatically.

| Setting | Meaning |
|---|---|
| `LLM_MODEL` | Which AI model to use (`provider:model`). Leave blank to run without AI. |
| `ANTHROPIC_API_KEY` / `OPENAI_API_KEY` / `GEMINI_API_KEY` / `GROQ_API_KEY` | Key for the provider named in `LLM_MODEL` |
| `SERPAPI_API_KEY` | Live Google Jobs listings |
| `ADZUNA_APP_ID`, `ADZUNA_APP_KEY` | Live Adzuna listings |
| `TAVILY_API_KEY` | Live course and event search |
| `DEMO_OFFLINE` | `true` forces built-in data even if keys are present. Fast, and never fails (good for presentations). |
| `OFFLINE_STEP_DELAY` | Seconds per loading step in offline mode (default `1.3`) so the progress screen is visible |
| `LLM_TIMEOUT` | Seconds to wait for each AI step before falling back (default `60`) |
| `CORS_ORIGINS` | Which websites may call the API (default `*`) |

> **Never commit `backend/.env` to Git.** It contains your private keys.

---

## 5. Option A: run with Docker (easiest)

1. Start **Docker Desktop** and wait until it says it's running.
2. In the project's root folder (where `docker-compose.yml` is), run:

   ```powershell
   docker compose up --build
   ```

   The first build takes a few minutes. Later starts are much faster.
3. When the logs show `Uvicorn running on http://0.0.0.0:8000` and the frontend is ready, open **http://localhost:3000**.
4. To stop: press `Ctrl + C`, then run `docker compose down`.

After changing `backend/.env`, restart with `docker compose up` (no rebuild needed). After changing code, run `docker compose up --build`.

---

## 6. Option B: run without Docker

You'll use **two terminals**: one for the backend (API) and one for the frontend (website).

### Terminal 1: backend

**Windows (PowerShell):**

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --port 8000
```

**macOS / Linux:**

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --port 8000
```

Leave it running. You should see `Uvicorn running on http://127.0.0.1:8000`.

> Next time, you only need to run the `Activate` line and the `uvicorn` line.

### Terminal 2: frontend

```powershell
cd frontend
npm install
npm run dev
```

Leave it running, then open **http://localhost:3000**.

> **Production mode** (faster pages): `npm run build`, then `npm start`.
> **Backend on another address?** Set `NEXT_PUBLIC_API_URL` before starting the frontend, e.g. PowerShell: `$env:NEXT_PUBLIC_API_URL="http://192.168.1.20:8000"; npm run dev`.

---

## 7. Use the app

1. **Your goal.** Search for or browse roles (60+ across AI & Data, Software, Security, Cloud, Emerging Tech, Design, Product and Enterprise), then choose a level and the kind of company you want.
2. **About you.** Pick your location (49 countries, 150+ cities, or "Remote (worldwide)"), your learning budget ($0 to $1,000), work style, weekly time, and how you learn best.
3. **Your CV.** Drag in a PDF or Word file, then click **Build my plan**. No CV handy? Click **Try with an example CV**.
4. **Your plan.** Read why it's planned this way, see the skills employers want, work through each phase, tick items off, open the **Update your CV** panel at the end of each phase, and click **Save as PDF** to keep a copy.

Your CV is processed in memory and never saved to disk.

---

## 8. Check that everything works

With the backend running, open **http://localhost:8000/api/health** in your browser. You'll see something like:

```json
{"ok": true, "llm": "google-gla:gemini-2.5-flash", "serpapi": true, "adzuna": false, "tavily": true}
```

- `"llm": "offline"` means no AI model is active. Check `LLM_MODEL` and that the matching key is filled in.
- `false` for a search service means its key is missing, so built-in data is used for that part.

You can also test the whole pipeline without the website:

```powershell
curl.exe -N -X POST http://localhost:8000/api/roadmap -F "preferences={}" -F "use_sample=true"
```

You should see a stream of `data: {...}` lines ending with `"type": "result"`.

---

## 9. Troubleshooting

| Problem | Fix |
|---|---|
| Website says **"We couldn't connect right now"** | The backend isn't running or isn't on port 8000. Start Terminal 1 and check http://localhost:8000/api/health. |
| `python` not found (Windows) | Reinstall Python with **"Add python.exe to PATH"** ticked, or use `py` instead of `python`. |
| `Activate.ps1 cannot be loaded because running scripts is disabled` | Run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once, then try again. |
| `Port 8000/3000 is already in use` | Close the other program using it, or use another port: `uvicorn app.main:app --port 8001` and set `NEXT_PUBLIC_API_URL=http://localhost:8001`. |
| **"Only N words could be read from your CV"** | Your PDF is probably a scanned image. Export it again from Word or Google Docs (File → Download → PDF), or upload the .docx. |
| **"We couldn't find any recognisable technical skills"** | Add a "Skills" section listing your tools and languages (e.g. Python, React, AWS). |
| Plan generation is slow | Live AI and job searches can take 20 to 60 seconds. Set `DEMO_OFFLINE=true` for instant results. |
| Job results look generic | Add `SERPAPI_API_KEY` and/or Adzuna keys. Without them, built-in market data is used. |
| `npm install` fails | Make sure Node.js is version 20 or newer (`node --version`). Delete `frontend/node_modules` and try again. |
| Docker: `env file ./backend/.env not found` | Create it first (see step 4). |
| AI errors in the backend log | Check the key and the model name. The app falls back to built-in logic automatically, so you still get a plan. |

---

## 10. Project structure

```
.
├── docker-compose.yml          # Runs backend + frontend together
├── backend/                    # Python API (FastAPI + Pydantic AI)
│   ├── .env.example            # Copy to .env and add your keys
│   ├── requirements.txt
│   ├── Dockerfile
│   └── app/
│       ├── main.py             # API endpoints (/api/health, /api/roadmap)
│       ├── pipeline.py         # The 4 steps: CV → job market → skill gaps → plan
│       ├── search.py           # Live job + course search (SerpApi, Adzuna, Tavily)
│       ├── cv_parser.py        # Reads PDF/DOCX CVs and checks they're readable
│       ├── schemas.py          # Data shapes shared with the website
│       ├── taxonomy.py         # Roles, levels, locations, budgets (single source of truth)
│       └── fixtures.py         # Built-in job market, courses, certificates and project ideas
└── frontend/                   # Website (Next.js + Tailwind + Framer Motion)
    ├── app/page.tsx            # 3-step setup wizard
    ├── components/
    │   ├── Loading.tsx         # Progress screen
    │   ├── RoadmapView.tsx     # The finished plan
    │   └── Select.tsx          # Searchable dropdown
    └── lib/
        ├── taxonomy.json       # Generated from backend/app/taxonomy.py
        └── taxonomy.ts         # Types
```

---

## 11. Customising roles, locations and data

- **Add a role, city, budget step or learning style:** edit `backend/app/taxonomy.py`, then regenerate the website's copy:

  ```powershell
  cd backend
  .\.venv\Scripts\python -m app.taxonomy
  ```

  Then add the new role's key skills to `ROLE_BANK` in `backend/app/fixtures.py` so offline mode knows what employers want for it.
- **Add courses or certificates:** add `R(...)` entries to `RESOURCES` in `fixtures.py`. Tags help match them to skill gaps.
- **Add local employers for a country:** extend `COMPANIES_BY_COUNTRY` in `fixtures.py`.
- **Add portfolio project ideas:** extend `PROJECT_IDEAS` in `fixtures.py`.
