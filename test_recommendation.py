#!/usr/bin/env python3
"""Test recommendation system with different stream inputs"""

import requests
import json

BASE_URL = "http://localhost:8000"

def test_stream(name, math_score, science_score, logical_reasoning, creativity, interests):
    """Test a specific stream input"""
    payload = {
        "user_id": f"test_{name}",
        "answers": {},
        "data": {
            "math_score": math_score,
            "science_score": science_score,
            "logical_reasoning": logical_reasoning,
            "creativity": creativity,
            "interests": interests
        }
    }
    
    response = requests.post(f"{BASE_URL}/recommend", json=payload)
    result = response.json()
    
    print(f"\n{'='*60}")
    print(f"TEST: {name}")
    print(f"  Input: math={math_score}, science={science_score}, logical={logical_reasoning}, creativity={creativity}")
    print(f"  Interests: {interests}")
    print(f"  RESULT: {result['predicted_stream']}")
    print(f"  Expected: {name}")
    print(f"  Courses: {result['courses']}")
    print(f"  Career Paths: {result['career_paths']}")
    return result['predicted_stream'] == name

# Test Science Stream
test1 = test_stream("Science", 90, 88, 90, 50, "computer science engineering technology")

# Test Commerce Stream  
test2 = test_stream("Commerce", 60, 55, 65, 70, "commerce business finance accounting")

# Test Arts Stream
test3 = test_stream("Arts", 50, 48, 55, 88, "arts design writing history social")

print(f"\n{'='*60}")
print(f"SUMMARY:")
print(f"  Science Test: {'✓ PASS' if test1 else '✗ FAIL'}")
print(f"  Commerce Test: {'✓ PASS' if test2 else '✗ FAIL'}")
print(f"  Arts Test: {'✓ PASS' if test3 else '✗ FAIL'}")
