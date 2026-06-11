from flask import Flask, render_template, jsonify, request
from datetime import datetime, timedelta
import json

app = Flask(__name__, template_folder='../templates', static_folder='../static')

# Mock data for sessions, tasks, and reminders
MOCK_DATA = {
    "2026-06-11": {
        "sessions": [
            {"id": 1, "title": "Team Standup", "time": "10:00 AM", "duration": "30 mins", "type": "session"},
            {"id": 2, "title": "Design Review", "time": "2:00 PM", "duration": "1 hour", "type": "session"},
        ],
        "tasks": [
            {"id": 1, "title": "Complete project proposal", "status": "pending", "type": "task"},
            {"id": 2, "title": "Review pull requests", "status": "pending", "type": "task"},
        ],
        "reminders": [
            {"id": 1, "title": "Client call", "time": "4:00 PM", "type": "reminder"},
        ]
    },
    "2026-06-12": {
        "sessions": [],
        "tasks": [
            {"id": 3, "title": "Write documentation", "status": "pending", "type": "task"},
        ],
        "reminders": []
    }
}

@app.route('/')
def dashboard():
    return render_template('dashboard.html')

@app.route('/api/events', methods=['GET'])
def get_events():
    date_str = request.args.get('date', datetime.now().strftime('%Y-%m-%d'))

    # Return mock data for the requested date
    events = MOCK_DATA.get(date_str, {
        "sessions": [],
        "tasks": [],
        "reminders": []
    })

    return jsonify({
        "date": date_str,
        "events": events
    })

@app.route('/api/events', methods=['POST'])
def add_event():
    data = request.json
    date_str = data.get('date')
    event_type = data.get('type')
    event_data = data.get('event')

    if date_str not in MOCK_DATA:
        MOCK_DATA[date_str] = {
            "sessions": [],
            "tasks": [],
            "reminders": []
        }

    if event_type in MOCK_DATA[date_str]:
        MOCK_DATA[date_str][event_type].append(event_data)

    return jsonify({"success": True, "message": "Event added"}), 201

if __name__ == '__main__':
    app.run(debug=True, port=5000)
