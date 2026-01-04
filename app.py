from flask import Flask, request, jsonify
from flask_migrate import Migrate
from flask_mail import Mail, Message
from models import db, Hero, Power, HeroPower
import os

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///heroes.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['MAIL_SERVER'] = os.environ.get('MAIL_SERVER', 'smtp.gmail.com')
app.config['MAIL_PORT'] = int(os.environ.get('MAIL_PORT', 587))
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = os.environ.get('MAIL_USERNAME')
app.config['MAIL_PASSWORD'] = os.environ.get('MAIL_PASSWORD')

mail = Mail(app)
db.init_app(app)
migrate = Migrate(app, db)

# Create tables if they don't exist
with app.app_context():
    db.create_all()

@app.route('/heroes')
def get_heroes():
    return jsonify([h.to_dict(only=('id', 'name', 'super_name')) for h in Hero.query.all()])

@app.route('/heroes/<int:id>')
def get_hero(id):
    hero = Hero.query.get(id)
    if hero:
        print(f"Fetching hero: {hero.name}")  # debug log
        return jsonify(hero.to_dict(only=('id', 'name', 'super_name', 'hero_powers')))
    return jsonify({"error": "Hero not found"}), 404

@app.route('/powers')
def get_powers():
    return jsonify([p.to_dict(only=('id', 'name', 'description')) for p in Power.query.all()])

@app.route('/powers/<int:id>')
def get_power(id):
    power = Power.query.get(id)
    if power:
        return jsonify(power.to_dict(only=('id', 'name', 'description')))
    return jsonify({"error": "Power not found"}), 404

@app.route('/powers/<int:id>', methods=['PATCH'])
def update_power(id):
    power = Power.query.get(id)
    if not power:
        return jsonify({"error": "Power not found"}), 404
    
    data = request.get_json()
    if not data or 'description' not in data:
        return jsonify({"errors": ["Description is required"]}), 400
    
    try:
        power.description = data['description']
        db.session.commit()
        return jsonify(power.to_dict(only=('id', 'name', 'description')))
    except ValueError as e:
        db.session.rollback()
        return jsonify({"errors": [str(e)]}), 400

@app.route('/hero_powers', methods=['POST'])
def create_hero_power():
    data = request.get_json()
    if not data:
        return jsonify({"errors": ["Request data is required"]}), 400
    
    required_fields = ['strength', 'power_id', 'hero_id']
    missing_fields = [field for field in required_fields if field not in data]
    if missing_fields:
        return jsonify({"errors": [f"Missing required fields: {', '.join(missing_fields)}"]}), 400
    
    # Check if hero and power exist
    hero = Hero.query.get(data['hero_id'])
    power = Power.query.get(data['power_id'])
    if not hero:
        return jsonify({"errors": ["Hero not found"]}), 400
    if not power:
        return jsonify({"errors": ["Power not found"]}), 400
    
    try:
        hp = HeroPower(
            strength=data['strength'],
            power_id=data['power_id'],
            hero_id=data['hero_id']
        )
        db.session.add(hp)
        db.session.commit()
        
        # Send email notification if mail is configured
        if app.config['MAIL_USERNAME']:
            msg = Message('New Hero Power Created', recipients=[app.config['MAIL_USERNAME']])
            msg.body = f"Hero: {hp.hero.name}\nPower: {hp.power.name}\nStrength: {hp.strength}"
            try:
                mail.send(msg)
            except Exception as e:
                print(f"Email failed: {e}")
        
        return jsonify(hp.to_dict(only=('id', 'hero_id', 'power_id', 'strength', 'hero', 'power'))), 201
    except ValueError as e:
        db.session.rollback()
        return jsonify({"errors": [str(e)]}), 400

if __name__ == '__main__':
    app.run(debug=True, port=5555)
