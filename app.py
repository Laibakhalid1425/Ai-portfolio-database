from flask import Flask, render_template, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)

# --- Database configuration ---
# This creates a file called portfolio.db in the same folder as this script.
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///portfolio.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)


# --- Database table ---
# Each row in this table = one contact form submission.
class Message(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    message = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'email': self.email,
            'message': self.message,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M'),
        }


# --- Page routes (these serve your 4 portfolio pages) ---
@app.route('/')
def home():
    return render_template('index.html')


@app.route('/about')
def about():
    return render_template('about.html')


@app.route('/projects')
def projects():
    return render_template('projects.html')


@app.route('/contact')
def contact():
    return render_template('contact.html')


# --- API route: saves a new contact form submission to the database ---
@app.route('/submit-message', methods=['POST'])
def submit_message():
    data = request.get_json()

    name = (data.get('name') or '').strip()
    email = (data.get('email') or '').strip()
    message_text = (data.get('message') or '').strip()

    if not name or not email or not message_text:
        return jsonify({'error': 'All fields are required.'}), 400

    new_message = Message(name=name, email=email, message=message_text)
    db.session.add(new_message)
    db.session.commit()

    return jsonify({'success': True, 'id': new_message.id}), 201


# --- Admin route: view all saved messages (simple, no login yet) ---
@app.route('/admin/messages')
def view_messages():
    all_messages = Message.query.order_by(Message.created_at.desc()).all()
    return render_template('admin_messages.html', messages=all_messages)


if __name__ == '__main__':
    with app.app_context():
        db.create_all()  # Creates portfolio.db and the Message table if they don't exist yet
    app.run(debug=False)
