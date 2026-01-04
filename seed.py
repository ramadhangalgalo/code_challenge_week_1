from app import app
from models import db, Hero, Power, HeroPower

with app.app_context():
    HeroPower.query.delete()
    Hero.query.delete()
    Power.query.delete()
    
    h1 = Hero(name="Kamala Khan", super_name="Ms. Marvel")
    h2 = Hero(name="Doreen Green", super_name="Squirrel Girl")
    h3 = Hero(name="Gwen Stacy", super_name="Spider-Gwen")
    h4 = Hero(name="Janet Van Dyne", super_name="The Wasp")
    h5 = Hero(name="Wanda Maximoff", super_name="Scarlet Witch")
    h6 = Hero(name="Carol Danvers", super_name="Captain Marvel")
    h7 = Hero(name="Jean Grey", super_name="Dark Phoenix")
    h8 = Hero(name="Ororo Munroe", super_name="Storm")
    h9 = Hero(name="Kitty Pryde", super_name="Shadowcat")
    h10 = Hero(name="Elektra Natchios", super_name="Elektra")
    
    db.session.add_all([h1, h2, h3, h4, h5, h6, h7, h8, h9, h10])
    
    p1 = Power(name="super strength", description="gives the wielder super-human strengths that allow them to lift heavy objects and overpower enemies")
    p2 = Power(name="flight", description="ability to fly at supersonic speeds through the air and reach incredible heights")
    p3 = Power(name="super human senses", description="allows the wielder to use her senses at a super-human level to detect danger and track enemies")
    p4 = Power(name="elasticity", description="can stretch the human body to extreme lengths and shapes while maintaining structural integrity")
    
    db.session.add_all([p1, p2, p3, p4])
    db.session.commit()
    
    hp1 = HeroPower(hero_id=1, power_id=2, strength="Strong")
    hp2 = HeroPower(hero_id=2, power_id=1, strength="Average")
    hp3 = HeroPower(hero_id=3, power_id=3, strength="Weak")
    hp4 = HeroPower(hero_id=4, power_id=2, strength="Strong")
    hp5 = HeroPower(hero_id=5, power_id=4, strength="Average")
    
    db.session.add_all([hp1, hp2, hp3, hp4, hp5])
    db.session.commit()
    
    print("Done seeding!")
