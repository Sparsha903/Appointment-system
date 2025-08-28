from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

USER = "patient"
PASS = "book123"

doctors = [
    {"name": "Dr. Smith", "specialty": "Cardiologist"},
    {"name": "Dr. Lee", "specialty": "Dermatologist"},
    {"name": "Dr. Patel", "specialty": "General Physician"},
]

appointments = []

@app.route('/')
def home():
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        if username == USER and password == PASS:
            return redirect(url_for('book_appointment'))
        else:
            error = "Invalid credentials"
    return render_template('login.html', error=error)

@app.route('/book', methods=['GET', 'POST'])
def book_appointment():
    message = None
    if request.method == 'POST':
        doc_name = request.form.get('doctor')
        date = request.form.get('date')
        if doc_name and date:
            appointments.append({"doctor": doc_name, "date": date})
            message = f"Appointment booked with {doc_name} on {date}."
        else:
            message = "Please select doctor and date."
    return render_template('book.html', doctors=doctors, message=message)

if __name__ == '__main__':
    app.run(debug=True)
