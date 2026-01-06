#!/usr/bin/env python3

from app import app
from models import db, Hero, Power, HeroPower

def test_database():
    with app.app_context():
        print("=== Database Test Results ===")
        
        # Test Heroes
        heroes = Hero.query.all()
        print(f"✓ Heroes loaded: {len(heroes)}")
        if heroes:
            hero = heroes[0]
            print(f"  Sample hero: {hero.name} ({hero.super_name})")
        
        # Test Powers
        powers = Power.query.all()
        print(f"✓ Powers loaded: {len(powers)}")
        if powers:
            power = powers[0]
            print(f"  Sample power: {power.name}")
            print(f"  Description length: {len(power.description)} chars")
        
        # Test HeroPowers
        hero_powers = HeroPower.query.all()
        print(f"✓ HeroPowers loaded: {len(hero_powers)}")
        if hero_powers:
            hp = hero_powers[0]
            print(f"  Sample: {hp.hero.name} has {hp.power.name} ({hp.strength})")
        
        # Test serialization
        if heroes:
            hero_dict = heroes[0].to_dict(only=('id', 'name', 'super_name', 'hero_powers'))
            print(f"✓ Hero serialization works: {len(hero_dict)} fields")
        
        print("\n=== All database tests passed! ===")
        return True

if __name__ == "__main__":
    test_database()