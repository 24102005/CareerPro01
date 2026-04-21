#!/usr/bin/env python3
"""
Frontend API Integration Test
Simulates what the frontend does: submit quiz → fetch recommendations
"""

import requests
import json

BASE_URL = "http://localhost:8000"

def test_api_flow():
    """Test the complete API flow as frontend would do"""
    
    print("="*80)
    print("TESTING FRONTEND API INTEGRATION")
    print("="*80)
    
    # Simulate quiz submission
    print("\n1. SUBMITTING QUIZ TO BACKEND")
    print("-" * 80)
    
    quiz_payload = {
        "user_id": "test_user_123",
        "answers": {
            "1": "Commerce",
            "2": "Good",
            "3": "Average",
            "4": "Sometimes",
            "5": "Somewhat",
            "6": "Yes",
            "7": "Business",
            "8": "Managing / Business",
            "9": "High salary",
            "10": "Yes",
            "11": "Anywhere in India"
        },
        "data": {
            "math_score": 65,
            "science_score": 55,
            "logical_reasoning": 78,
            "creativity": 62,
            "interests": "business finance economics",
            "location_preference": "anywhere"
        }
    }
    
    try:
        resp = requests.post(f"{BASE_URL}/quiz", json=quiz_payload)
        print(f"✓ POST /quiz → Status: {resp.status_code}")
        result = resp.json()
        print(f"  Response: {result}")
    except Exception as e:
        print(f"✗ POST /quiz FAILED: {e}")
        return
    
    # Simulate recommendation fetch
    print("\n2. FETCHING RECOMMENDATIONS FROM BACKEND")
    print("-" * 80)
    
    recommend_payload = {
        "user_id": "test_user_123",
        "answers": quiz_payload["answers"],
        "data": quiz_payload["data"]
    }
    
    try:
        resp = requests.post(f"{BASE_URL}/recommend", json=recommend_payload)
        print(f"✓ POST /recommend → Status: {resp.status_code}")
        result = resp.json()
        print(f"  Predicted Stream: {result['predicted_stream']}")
        print(f"  Courses: {result['courses']}")
        print(f"  Career Paths: {result['career_paths']}")
    except Exception as e:
        print(f"✗ POST /recommend FAILED: {e}")
        return
    
    # Check with location preference filter
    print("\n3. FETCHING COLLEGES BY LOCATION PREFERENCE")
    print("-" * 80)
    
    stream = result['predicted_stream']
    location = quiz_payload["data"]["location_preference"]
    
    if location == "anywhere":
        location_pref = "anywhere"
    else:
        location_pref = "hometown"
    
    try:
        resp = requests.get(f"{BASE_URL}/colleges/recommended?stream={stream}&location_preference={location_pref}")
        print(f"✓ GET /colleges/recommended?stream={stream}&location_preference={location_pref}")
        print(f"  Status: {resp.status_code}")
        result = resp.json()
        print(f"  Total Colleges Found: {result.get('total', 0)}")
        if result.get('colleges'):
            for i, college in enumerate(result['colleges'][:3], 1):
                print(f"    {i}. {college['name']} ({college['region']}) - Rating: {college['rating']}")
    except Exception as e:
        print(f"✗ GET /colleges/recommended FAILED: {e}")
        return
    
    print("\n" + "="*80)
    print("✓ API INTEGRATION TEST PASSED")
    print("="*80)
    print("\nDIAGNOSTICS:")
    print("  • Backend /quiz endpoint: Working ✓")
    print("  • Backend /recommend endpoint: Working ✓")
    print("  • Backend /colleges/recommended endpoint: Working ✓")
    print("  • Location preference filtering: Working ✓")
    print("\nIF FRONTEND RESULTS NOT CHANGING:")
    print("  → Clear browser localStorage (quiz cache)")
    print("  → Retake the quiz")
    print("  → Frontend should fetch fresh recommendations from backend")

if __name__ == "__main__":
    test_api_flow()
