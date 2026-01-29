from flask import Flask, render_template, request, redirect, url_for, session
from scheduler import schedule_events_csp
from events import Event

app = Flask(__name__)
app.secret_key = "supersecretkey"  # required for session

# --- Home Page ---
@app.route("/")
@app.route("/home")
def home():
    return render_template("home.html")


# --- Events Page ---
@app.route("/index", methods=["GET", "POST"])
def index():
    if "events" not in session:
        session["events"] = []

    if request.method == "POST":
        event = {
            "name": request.form["name"],
            "duration": int(request.form["duration"]),
            "venue": request.form["venue"],
            "resources": request.form["resources"].split(",") if request.form["resources"] else [],
            "priority": request.form["priority"],
            "assigned_slot": None,
            "assigned_venue": None
        }
        events = session["events"]
        events.append(event)
        session["events"] = events
        session.modified = True
        return redirect(url_for("index"))

    return render_template("index.html", events=session["events"])


# --- Schedule Events (using CSP scheduler) ---
@app.route("/schedule")
def schedule():
    if "events" not in session or not session["events"]:
        return redirect(url_for("index"))

    # Convert session dicts to Event objects
    events = [Event.from_dict(e) for e in session["events"]]

    # Run CSP scheduler
    success = schedule_events_csp(events)

    if success:
        # Update session using Event.to_dict()
        session["events"] = [e.to_dict() for e in events]
        session.modified = True
    else:
        print("⚠️ Scheduling failed — no valid combination found!")

    return render_template("schedule.html", events=session["events"])


# --- Clear All Events ---
@app.route("/clear")
def clear_events():
    session.pop("events", None)  # remove events key from session
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
