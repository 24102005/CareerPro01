#!/usr/bin/env python3
"""Test if the Commerce stream fix works"""

import requests
import json

BASE_URL = "http://localhost:8000"

# Simulate what the backend receives when user selects Commerce with good academic scores
# The NEW scoring logic in quiz.tsx will adjust these before sending

test_cases = [
    {
        "name": "Commerce (with score adjustments from new quiz logic)",
        "data": {
            "math_score": 53,  # Math reduced from 75 (base) by 15 for commerce
            "science_score": 47,  # Science reduced from 70 (base) by 20 for commerce  
            "logical_reasoning": 78,  # Logic boosted for commerce
            "creativity": 60,  # Normal
            "interests": "business finance economics accounting"
        },
        "expected": "Commerce"
    },
    {
        "name": "Science (with score boosts from new quiz logic)",
        "data": {
            "math_score": 88,  # Math + 5 boost
            "science_score": 92,  # Science + 5 boost
            "logical_reasoning": 85,  # Logic + 5 boost
            "creativity": 50,
            "interests": "science technology engineering computer"
        },
        "expected": "Science"
    },
    {
        "name": "Arts (with creativity boost from new quiz logic)",
        "data": {
            "math_score": 45,  # Math reduced
            "science_score": 40,  # Science heavily reduced
            "logical_reasoning": 55,
            "creativity": 88,  # Creativity boosted by +20 for arts
            "interests": "arts design social writing history"
        },
        "expected": "Arts"
    }
]

print("Testing Recommendation System Fix\n" + "="*60)

passed = 0
failed = 0

for test in test_cases:
    payload = {
        "user_id": f"test_{test['name']}",
        "answers": {},
        "data": test['data']
    }
    
    response = requests.post(f"{BASE_URL}/recommend", json=payload)
    result = response.json()
    predicted = result['predicted_stream']
    
    status = "✓ PASS" if predicted == test['expected'] else "✗ FAIL"
    if predicted == test['expected']:
        passed += 1
    else:
        failed += 1
    
    print(f"\n{test['name']}")
    print(f"  Math: {test['data']['math_score']}, Science: {test['data']['science_score']}")
    print(f"  Logic: {test['data']['logical_reasoning']}, Creativity: {test['data']['creativity']}")
    print(f"  Interests: {test['data']['interests']}")
    print(f"  Expected: {test['expected']}, Got: {predicted} {status}")

print(f"\n{'='*60}")
print(f"Results: {passed} passed, {failed} failed")
if failed == 0:
    print("✓ ALL TESTS PASSED - Commerce stream now works correctly!")
else:
    print(f"✗ {failed} test(s) failed - more fixes needed")
