# Planit


## Folder Structure
```css
my-calendar/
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