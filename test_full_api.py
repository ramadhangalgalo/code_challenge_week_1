#!/usr/bin/env python3

import subprocess
import time
import requests
import json
import sys
import os

def start_server():
    """Start the Flask server in background"""
    try:
        # Kill any existing processes
        subprocess.run(["pkill", "-f", "python.*app.py"], stderr=subprocess.DEVNULL)
        time.sleep(1)
        
        # Start server
        process = subprocess.Popen(
            ["python", "app.py"],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            cwd="/home/prime/moringa-projects/phase-4/code_challenge_week_1"
        )
        
        # Wait for server to start
        time.sleep(3)
        return process
    except Exception as e:
        print(f"Error starting server: {e}")
        return None

def test_endpoint(method, url, data=None, expected_status=200):
    """Test an API endpoint"""
    try:
        if method == "GET":
            response = requests.get(url, timeout=5)
        elif method == "POST":
            response = requests.post(url, json=data, timeout=5)
        elif method == "PATCH":
            response = requests.patch(url, json=data, timeout=5)
        
        print(f"{method} {url}")
        print(f"Status: {response.status_code} (expected: {expected_status})")
        
        if response.status_code == expected_status:
            print("✓ PASSED")
        else:
            print("✗ FAILED")
            
        try:
            result = response.json()
            if isinstance(result, list):
                print(f"Response: List with {len(result)} items")
            else:
                print(f"Response: {json.dumps(result, indent=2)[:200]}...")
        except:
            print("Response: Non-JSON response")
            
        print("-" * 50)
        return response.status_code == expected_status
        
    except requests.exceptions.ConnectionError:
        print(f"✗ FAILED - Could not connect to server")
        print("-" * 50)
        return False
    except Exception as e:
        print(f"✗ FAILED - {e}")
        print("-" * 50)
        return False

def run_tests():
    """Run all API tests"""
    BASE_URL = "http://localhost:5555"
    
    print("=== Flask Superheroes API Test Suite ===\n")
    
    tests = [
        ("GET", f"{BASE_URL}/heroes", None, 200),
        ("GET", f"{BASE_URL}/heroes/1", None, 200),
        ("GET", f"{BASE_URL}/heroes/999", None, 404),
        ("GET", f"{BASE_URL}/powers", None, 200),
        ("GET", f"{BASE_URL}/powers/1", None, 200),
        ("PATCH", f"{BASE_URL}/powers/1", {"description": "Updated super strength power that gives incredible physical abilities"}, 200),
        ("PATCH", f"{BASE_URL}/powers/1", {"description": "Too short"}, 400),
        ("POST", f"{BASE_URL}/hero_powers", {"strength": "Average", "power_id": 1, "hero_id": 3}, 201),
        ("POST", f"{BASE_URL}/hero_powers", {"strength": "Invalid", "power_id": 1, "hero_id": 3}, 400),
    ]
    
    passed = 0
    total = len(tests)
    
    for method, url, data, expected_status in tests:
        if test_endpoint(method, url, data, expected_status):
            passed += 1
    
    print(f"\n=== Test Results: {passed}/{total} tests passed ===")
    return passed == total

if __name__ == "__main__":
    # Change to project directory
    os.chdir("/home/prime/moringa-projects/phase-4/code_challenge_week_1")
    
    # Activate virtual environment and start server
    print("Starting Flask server...")
    server_process = start_server()
    
    if server_process:
        try:
            # Run tests
            success = run_tests()
            
            if success:
                print("\n🎉 All tests passed! Your Flask API is working perfectly!")
            else:
                print("\n⚠️  Some tests failed. Check the output above.")
                
        finally:
            # Clean up
            print("\nStopping server...")
            server_process.terminate()
            subprocess.run(["pkill", "-f", "python.*app.py"], stderr=subprocess.DEVNULL)
    else:
        print("Failed to start server. Please check your setup.")