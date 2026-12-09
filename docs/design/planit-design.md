# Planit target design

The full-featured calendar Planit aims to become: a calendar web app with login, task management, an animated planet background, and multiple calendar views similar to Google Calendar. **Most of this is planned, not implemented.** What exists today (a static month view and a terminal date navigator) is described in the root [README.md](../../README.md); unscheduled ideas live in [TODO.md](../../TODO.md).

---

## Scope & phasing

- **Phase 1 (Personal MVP)**: Build a local-first personal web app first (no login or backend yet) with the Planit space theme, daily tasks, and a JSON data format shared with `cli.py` (which remains as a companion CLI for date calculations and local task access).
- **Later phases**: Add user authentication, a multi-user backend, and external sync—such as using Google Calendar as a sync intermediary with Mentorion, or direct Mentorion–Planit integration.
- **Out of scope**: Spaced-repetition / revision tasks are intentionally excluded from Planit because they are handled by the separate Mentorion project.

---

## Project overview

Target functionality:

- **User Authentication**: Login (and optional registration) system.
- **Dynamic Calendar**: Month, Week, and Day views.
- **Task Management**: Add, view, and delete tasks/events for specific dates.
- **Animated Background**: Orbiting planets for a visually appealing interface.
- **Responsive Design**: Works on desktop, tablet, and mobile.
- **Scalable Architecture**: Designed for front-end/back-end separation and multi-user support.

---

## Target folder structure

Planned layout once the app grows beyond the current single-page prototype (none of these subfolders exist yet):

```text
Planit/
│
├── index.html               # Landing page or calendar page
├── login.html               # Login page
├── register.html            # Optional registration page
│
├── css/
│   ├── style.css            # Main styles
│   ├── calendar.css         # Calendar-specific styles
│   └── login.css            # Login form styles
│
├── js/
│   ├── main.js              # Calendar logic & events
│   ├── login.js             # Login form logic
│   └── animation.js         # Background planets animation
│
├── assets/
│   ├── images/              # Planet images, background graphics
│   └── icons/               # Icons for tasks/events
│
├── backend/                 # Optional backend folder
│   ├── app.py               # Python Flask app or FastAPI
│   ├── database.py          # Database connection & models
│   └── routes.py            # API routes for login, tasks, etc.
│
├── data/                    # For local JSON storage (if not using DB)
│   └── tasks.json
│
└── README.md
```

---

## Features breakdown

### 1. User Authentication

- Login page with form validation.
- Optional registration page.
- Password hashing recommended if storing credentials in backend.
- Backend storage suggested for multi-user apps (Python + DB).

### 2. Calendar Views

- **Day View**: Hourly schedule with tasks displayed at corresponding times.
- **Week View**: Horizontal timeline with days as columns, showing task blocks.
- **Month View**: Grid layout with dynamic days, highlights today’s date.
- **Year View (Optional)**: 12-month overview with task indicators.
- Highlight today’s date.
- Users can select default view upon login.

### 3. Task Management

- Add task/event to a specific date.
- Modal form to input title, time, description.
- Task persistence options:
  - **Front-end only**: `localStorage` or in-memory JS object (prototype/testing).
  - **Backend**: REST API with Python (Flask/FastAPI) for multi-user persistence.
- Task color-coding by category or priority.

### 4. Animated Planet Background

- CSS or Canvas-based orbiting planets.
- Different orbit radii and speeds for multiple planets.
- Example CSS snippet for orbit animation:

```css
.planet {
    width: 50px;
    height: 50px;
    border-radius: 50%;
    position: absolute;
    top: 50%;
    left: 50%;
    transform-origin: -100px 0;
    animation: orbit 10s linear infinite;
}

@keyframes orbit {
    from { transform: rotate(0deg) translateX(100px); }
    to { transform: rotate(360deg) translateX(100px); }
}
```

### 5. Additional Enhancements

- Dark mode toggle.
- Responsive design for mobile, tablet, and desktop.
- Smooth transitions between Day, Week, Month, and Year views.
- Optional interactive task animations (e.g., flying into the timetable).

---

## Backend suggestions

- **Python (Flask/FastAPI)** is recommended for:
  - Login/authentication.
  - CRUD operations for tasks/events.
  - Handling multiple users.
- **API endpoints example** (add, fetch, and delete tasks):
  - `POST /tasks` → Add a task.
  - `GET /tasks?date=YYYY-MM-DD` → Get tasks for a specific date.
  - `DELETE /tasks/:id` → Delete task by ID.
- Frontend interacts via `fetch()` or `axios`.

### Planned backend setup

Once `backend/` exists, set it up like this (the current frontend needs none of it; see the README quick start):

```bash
# Create virtual environment
python -m venv venv

# Activate environment (Windows)
venv\Scripts\activate

# Activate environment (Mac/Linux)
source venv/bin/activate

# Install dependencies
pip install flask fastapi uvicorn

# Run backend (Flask example)
python backend/app.py

# Or run backend (FastAPI + uvicorn example)
uvicorn backend.app:app --reload
```
