#!/usr/bin/env python3
"""Test the new location-based college recommendations"""

import requests
import json

BASE_URL = "http://localhost:8000"

def test_location_colleges():
    """Test college recommendations with location preference"""
    
    test_cases = [
        {
            "name": "Commerce - Hometown (J&K)",
            "stream": "Commerce",
            "location_preference": "hometown",
            "expected_region": "Jammu & Kashmir"
        },
        {
            "name": "Commerce - Anywhere in India",
            "stream": "Commerce",
            "location_preference": "anywhere",
            "has_other_regions": True
        },
        {
            "name": "Science - Hometown (J&K)",
            "stream": "Science",
            "location_preference": "hometown",
            "expected_region": "Jammu & Kashmir"
        },
        {
            "name": "Science - Anywhere (should include premier institutes)",
            "stream": "Science",
            "location_preference": "anywhere",
            "expected_types": ["Premier Institute", "Government", "Private"]
        },
        {
            "name": "Arts - Anywhere in India",
            "stream": "Arts",
            "location_preference": "anywhere",
            "has_colleges": True
        }
    ]
    
    print("Testing Location-Based College Recommendations\n" + "="*70)
    
    for test in test_cases:
        try:
            url = f"{BASE_URL}/colleges/recommended?stream={test['stream']}&location_preference={test['location_preference']}"
            response = requests.get(url)
            result = response.json()
            
            print(f"\n{test['name']}")
            print(f"  URL: /colleges/recommended?stream={test['stream']}&location_preference={test['location_preference']}")
            print(f"  Status: {response.status_code}")
            print(f"  Colleges Found: {result.get('total', 0)}")
            
            if result.get('colleges'):
                # Show top 3 colleges
                for i, college in enumerate(result['colleges'][:3], 1):
                    print(f"    {i}. {college['name']} ({college['region']}) - Rating: {college['rating']}")
                    print(f"       Type: {college['type']}, Specialties: {', '.join(college['specialties'][:2])}")
                
                # Verify expectations
                if 'expected_region' in test:
                    regions = [c['region'] for c in result['colleges']]
                    if test['expected_region'] in regions:
                        print(f"  ✓ Verified: Found colleges from {test['expected_region']}")
                    else:
                        print(f"  ✗ Issue: Expected {test['expected_region']} but got {set(regions)}")
                
                if 'has_other_regions' in test and test['has_other_regions']:
                    regions = set(c['region'] for c in result['colleges'])
                    if len(regions) > 1 or 'Jammu & Kashmir' not in regions:
                        print(f"  ✓ Verified: Multiple regions found: {regions}")
                    else:
                        print(f"  ✗ Issue: Expected multiple regions")
            else:
                print(f"  ⚠ No colleges found")
        
        except Exception as e:
            print(f"\n{test['name']}")
            print(f"  ERROR: {str(e)}")

if __name__ == "__main__":
    test_location_colleges()
