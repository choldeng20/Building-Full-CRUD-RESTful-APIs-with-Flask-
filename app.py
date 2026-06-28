from flask import Flask, jsonify, request

app = Flask(__name__)

# Simulated data
class Event:
    def __init__(self, id, title):
        self.id = id
        self.title = title

    def to_dict(self):
        return {"id": self.id, "title": self.title}

# In-memory "database"
events = [
    Event(1, "Tech Meetup"),
    Event(2, "Python Workshop")
]

def find_event_by_id(event_id):
    """Helper to find an event by ID in the in-memory store."""
    return next((event for event in events if event.id == event_id), None)

# TODO: Task 1 - Define the Problem
# Create a new event from JSON input
@app.route("/events", methods=["POST"])
def create_event():
    request_data = request.get_json()
    if not request_data or "title" not in request_data:
        return jsonify({"error": "Missing required field: title"}), 400

    title = request_data.get("title")
    if not isinstance(title, str) or not title.strip():
        return jsonify({"error": "Title must be a non-empty string"}), 400

    next_id = max((event.id for event in events), default=0) + 1
    event = Event(next_id, title.strip())
    events.append(event)

    return jsonify(event.to_dict()), 201

# TODO: Task 1 - Define the Problem
# Update the title of an existing event
@app.route("/events/<int:event_id>", methods=["PATCH"])
def update_event(event_id):
    event = find_event_by_id(event_id)
    if event is None:
        return jsonify({"error": "Event not found"}), 404

    request_data = request.get_json()
    if not request_data or "title" not in request_data:
        return jsonify({"error": "Missing required field: title"}), 400

    title = request_data.get("title")
    if not isinstance(title, str) or not title.strip():
        return jsonify({"error": "Title must be a non-empty string"}), 400

    event.title = title.strip()
    return jsonify(event.to_dict()), 200

# TODO: Task 1 - Define the Problem
# Remove an event from the list
@app.route("/events/<int:event_id>", methods=["DELETE"])
def delete_event(event_id):
    event = find_event_by_id(event_id)
    if event is None:
        return jsonify({"error": "Event not found"}), 404

    events.remove(event)
    return "", 204

if __name__ == "__main__":
    app.run(debug=True)
