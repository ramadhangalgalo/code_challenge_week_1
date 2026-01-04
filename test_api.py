import requests
import json

BASE_URL = "http://localhost:5555"

def test_get_heroes():
    print("\n=== Testing GET /heroes ===")
    response = requests.get(f"{BASE_URL}/heroes")
    print(f"Status: {response.status_code}")
    print(json.dumps(response.json(), indent=2))

def test_get_hero(hero_id):
    print(f"\n=== Testing GET /heroes/{hero_id} ===")
    response = requests.get(f"{BASE_URL}/heroes/{hero_id}")
    print(f"Status: {response.status_code}")
    print(json.dumps(response.json(), indent=2))

def test_get_hero_not_found():
    print("\n=== Testing GET /heroes/999 (Not Found) ===")
    response = requests.get(f"{BASE_URL}/heroes/999")
    print(f"Status: {response.status_code}")
    print(json.dumps(response.json(), indent=2))

def test_get_powers():
    print("\n=== Testing GET /powers ===")
    response = requests.get(f"{BASE_URL}/powers")
    print(f"Status: {response.status_code}")
    print(json.dumps(response.json(), indent=2))

def test_get_power(power_id):
    print(f"\n=== Testing GET /powers/{power_id} ===")
    response = requests.get(f"{BASE_URL}/powers/{power_id}")
    print(f"Status: {response.status_code}")
    print(json.dumps(response.json(), indent=2))

def test_patch_power(power_id):
    print(f"\n=== Testing PATCH /powers/{power_id} ===")
    data = {"description": "Updated description with more than 20 characters for validation"}
    response = requests.patch(f"{BASE_URL}/powers/{power_id}", json=data)
    print(f"Status: {response.status_code}")
    print(json.dumps(response.json(), indent=2))

def test_patch_power_invalid():
    print("\n=== Testing PATCH /powers/1 (Invalid - short description) ===")
    data = {"description": "Too short"}
    response = requests.patch(f"{BASE_URL}/powers/1", json=data)
    print(f"Status: {response.status_code}")
    print(json.dumps(response.json(), indent=2))

def test_post_hero_power():
    print("\n=== Testing POST /hero_powers ===")
    data = {
        "strength": "Average",
        "power_id": 1,
        "hero_id": 3
    }
    response = requests.post(f"{BASE_URL}/hero_powers", json=data)
    print(f"Status: {response.status_code}")
    print(json.dumps(response.json(), indent=2))

def test_post_hero_power_invalid():
    print("\n=== Testing POST /hero_powers (Invalid strength) ===")
    data = {
        "strength": "Invalid",
        "power_id": 1,
        "hero_id": 3
    }
    response = requests.post(f"{BASE_URL}/hero_powers", json=data)
    print(f"Status: {response.status_code}")
    print(json.dumps(response.json(), indent=2))

if __name__ == "__main__":
    print("Starting API Tests...")
    print("Make sure the Flask server is running on port 5555")
    
    try:
        test_get_heroes()
        test_get_hero(1)
        test_get_hero_not_found()
        test_get_powers()
        test_get_power(1)
        test_patch_power(1)
        test_patch_power_invalid()
        test_post_hero_power()
        test_post_hero_power_invalid()
        
        print("\n=== All tests completed! ===")
    except requests.exceptions.ConnectionError:
        print("\nError: Could not connect to the server. Make sure it's running on port 5555")
