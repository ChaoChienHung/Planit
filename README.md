# Planit

A dynamic and interactive calendar web application with login, task management, animated planet background, and multiple calendar views similar to Google Calendar.

---

## **Project Overview**

This project aims to build a full-featured calendar application with the following functionalities:

- **User Authentication**: Login (and optional registration) system.
- **Dynamic Calendar**: Month, Week, and Day views.
- **Task Management**: Add, view, and delete tasks/events for specific dates.
- **Animated Background**: Orbiting planets for a visually appealing interface.
- **Responsive Design**: Works on desktop, tablet, and mobile.
- **Scalable Architecture**: Designed for front-end/back-end separation and multi-user support.

---

## Folder Structure
```css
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

## **Features Breakdown**

### **1. User Authentication**
- Login page with form validation.
- Optional registration page.
- Password hashing recommended if storing credentials in backend.
- Backend storage suggested for multi-user apps (Python + DB).

### **2. Calendar Views**
- **Day View**: Hourly schedule with tasks displayed at corresponding times.
- **Week View**: Horizontal timeline with days as columns, showing task blocks.
- **Month View**: Grid layout with dynamic days, highlights today’s date.
- **Year View (Optional)**: 12-month overview with task indicators.
- Highlight today’s date.
- Users can select default view upon login.

### **3. Task Management**
- Add task/event to a specific date.
- Modal form to input title, time, description.
- Task persistence options:
  - **Front-end only**: `localStorage` or in-memory JS object (prototype/testing).
  - **Backend**: REST API with Python (Flask/FastAPI) for multi-user persistence.
- Task color-coding by category or priority.

### **4. Animated Planet Background**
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

---

### **5. Additional Enhancements**
- Dark mode toggle.
- Responsive design for mobile, tablet, and desktop.
- Smooth transitions between Day, Week, Month, and Year views.
- Optional interactive task animations (e.g., flying into the timetable).

### **Backend Suggestions**
- **Python (Flask/FastAPI)** is recommended for:
  - Login/authentication.
  - CRUD operations for tasks/events.
  - Handling multiple users.
- **API Endpoints Example**:
 - Add, fetch, and delete tasks.
- Frontend interacts via `fetch()` or `axios`.

- **API Endpoints example:**
  - `POST /tasks` → Add a task.
  - `GET /tasks?date=YYYY-MM-DD` → Get tasks for a specific date.
  - `DELETE /tasks/:id` → Delete task by ID.

- Frontend interacts via `fetch()` or `axios`.

---

### **Getting Started**
1. Clone the repository:
```bash
git clone <repository-url>
cd my-calendar
```
2. Open index.html or login.html in a browser for frontend prototype.
3. Optional: Set up backend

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

## Future Enhancements
* Recurring tasks/events.
* Drag-and-drop task management.
* Notifications/reminders.
* User profile customization.
* Integration with external calendar APIs (Google Calendar, Outlook).