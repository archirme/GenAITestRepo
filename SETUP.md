# Setup Guide

## Project Overview

This is a Python Flask web application with a dashboard that displays events, tasks, and reminders. The dashboard includes a date picker that defaults to the current date and loads all sessions, tasks, and reminders for the selected date in Daily view.

## Requirements

- Python 3.8+
- Flask
- Modern web browser (Chrome, Firefox, Safari, Edge)

## Installation

### Backend Setup

1. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

### Running the Application

1. Activate the virtual environment (if not already active):
```bash
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Start the Flask application:
```bash
python app/main.py
```

The application will start on `http://localhost:5000`

3. Open your browser and navigate to `http://localhost:5000`

## Features

### Dashboard View
- **Daily View (Default)**: Shows the current date by default
- **Date Picker**: Select any date to view events for that day
- **Quick Navigation**: "Today" button to quickly return to the current date

### Event Categories
1. **Sessions**: Time-scheduled events with duration
2. **Tasks**: Action items with status tracking
3. **Reminders**: Time-based alerts and notifications

### Date Formatting
All dates are formatted using the ordinal date pattern:
- 1st Sept 2026
- 2nd Aug 2026
- 3rd Jan 2026
- etc.

## Project Structure

```
.
├── app/
│   └── main.py              # Flask application and API endpoints
├── docs/
│   └── ui.md               # UI coding standards
├── templates/
│   └── dashboard.html      # Main dashboard HTML template
├── requirements.txt        # Python dependencies
├── package.json           # Frontend dependencies
├── README.md              # Project description
└── SETUP.md              # This file
```

## API Endpoints

### GET /api/events
Retrieves events for a specific date.

**Parameters:**
- `date` (query): Date in YYYY-MM-DD format (defaults to today)

**Response:**
```json
{
  "date": "2026-06-11",
  "events": {
    "sessions": [...],
    "tasks": [...],
    "reminders": [...]
  }
}
```

### POST /api/events
Adds a new event to a specific date.

**Request Body:**
```json
{
  "date": "2026-06-11",
  "type": "sessions|tasks|reminders",
  "event": {
    "id": 1,
    "title": "Event Title",
    "...": "other fields based on type"
  }
}
```

## UI Standards

All UI components follow the standards outlined in `docs/ui.md`:
- Only shadcn/ui components are used
- No custom components are created
- Date formatting uses date-fns library
- Tailwind CSS is used for styling

## Development

### Hot Reload
To enable hot reload during development, use:
```bash
python -m flask --app app.main run --debug
```

### Mock Data
The application includes mock data for demonstration purposes. Data is stored in `MOCK_DATA` dictionary in `app/main.py`.

## Troubleshooting

### Port Already in Use
If port 5000 is already in use, modify the Flask app configuration:
```python
app.run(debug=True, port=5001)  # Use a different port
```

### Virtual Environment Issues
Ensure you're using the correct Python version:
```bash
python --version  # Should be 3.8 or higher
```

## Next Steps

1. Enhance the mock data with real database integration
2. Add authentication and user management
3. Implement event creation and editing forms
4. Add recurring event support
5. Implement calendar view (weekly, monthly)
