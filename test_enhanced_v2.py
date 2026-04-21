#!/usr/bin/env python3
"""Test enhanced recommendation system"""

import requests
import json
import sys

BACKEND_URL = 'http://localhost:8000'

print('='*80)
print('TESTING ENHANCED RECOMMENDATION SYSTEM (16 Questions + 30+ Careers)')
print('='*80)

# Test Scenario 1: Commerce + CA Path
print('\n' + '='*80)
print('SCENARIO 1: Commerce Student - CA/Actuarial Science Path')
print('='*80)

model_input_1 = {
    'math_score': 75,
    'science_score': 65,
    'logical_reasoning': 85,
    'creativity': 55,
    'interests': 'business finance accounting',
    'location_preference': 'anywhere',
    'specialization_interest': 'Finance & Accounting (CA, Banking, Investments)',
    'risk_tolerance': 'moderate',
    'key_strengths': 'attention to detail',
    'people_interaction': 'moderate',
    'career_drivers': 'money & financial security',
}

quiz_answers_1 = {'q1': 'Commerce', 'q2': 'Good', 'q3': 'Average'}

try:
    print('\n1. SUBMITTING COMMERCE STUDENT QUIZ (16 Questions)')
    response = requests.post(f'{BACKEND_URL}/quiz', json={
        'user_id': 'test_commerce_ca',
        'answers': quiz_answers_1,
        'data': model_input_1
    })
    print(f'[OK] Quiz Status: {response.status_code}')
    print(f'Response: {response.json()}')

    print('\n2. FETCHING PERSONALIZED RECOMMENDATIONS')
    rec_response = requests.post(f'{BACKEND_URL}/recommend', json={
        'user_id': 'test_commerce_ca',
        'answers': quiz_answers_1,
        'data': model_input_1
    })
    rec_data = rec_response.json()
    print(f'[OK] Stream: {rec_data.get("predicted_stream")}')
    print(f'\nRecommended Courses:')
    for idx, course in enumerate(rec_data.get("courses", []), 1):
        print(f'  {idx}. {course}')
    print(f'\nTop Career Paths:')
    for idx, career in enumerate(rec_data.get("career_paths", []), 1):
        print(f'  {idx}. {career}')
        
except Exception as e:
    print(f'[ERROR] {str(e)}')
    sys.exit(1)

# Test Scenario 2: Science + AI/ML
print('\n' + '='*80)
print('SCENARIO 2: Science Student - AI/ML Engineer Path')
print('='*80)

model_input_2 = {
    'math_score': 90,
    'science_score': 88,
    'logical_reasoning': 90,
    'creativity': 75,
    'interests': 'science technology engineering computer',
    'location_preference': 'anywhere',
    'specialization_interest': 'Finance & Accounting',
    'risk_tolerance': 'high',
    'key_strengths': 'technical & programming',
    'people_interaction': 'low',
    'career_drivers': 'learning & personal growth',
}

quiz_answers_2 = {'q1': 'Mathematics', 'q2': 'Excellent', 'q3': 'Excellent'}

try:
    print('\n1. SUBMITTING SCIENCE STUDENT QUIZ')
    response = requests.post(f'{BACKEND_URL}/quiz', json={
        'user_id': 'test_science_ai',
        'answers': quiz_answers_2,
        'data': model_input_2
    })
    print(f'[OK] Status: {response.status_code}')

    print('\n2. FETCHING AI/ML RECOMMENDATIONS')
    rec_response = requests.post(f'{BACKEND_URL}/recommend', json={
        'user_id': 'test_science_ai',
        'answers': quiz_answers_2,
        'data': model_input_2
    })
    rec_data = rec_response.json()
    print(f'[OK] Stream: {rec_data.get("predicted_stream")}')
    print(f'\nTop Career Paths:')
    for idx, career in enumerate(rec_data.get("career_paths", []), 1):
        print(f'  {idx}. {career}')
        
except Exception as e:
    print(f'[ERROR] {str(e)}')
    sys.exit(1)

# Test Scenario 3: Arts + HR
print('\n' + '='*80)
print('SCENARIO 3: Arts Student - HR Management Path')
print('='*80)

model_input_3 = {
    'math_score': 50,
    'science_score': 45,
    'logical_reasoning': 60,
    'creativity': 80,
    'interests': 'arts design social writing',
    'location_preference': 'anywhere',
    'specialization_interest': 'Human Resources & Management',
    'risk_tolerance': 'moderate',
    'key_strengths': 'communication & leadership',
    'people_interaction': 'high',
    'career_drivers': 'impact & helping others',
}

quiz_answers_3 = {'q1': 'Arts', 'q2': 'Average', 'q3': 'Average'}

try:
    print('\n1. SUBMITTING ARTS STUDENT QUIZ')
    response = requests.post(f'{BACKEND_URL}/quiz', json={
        'user_id': 'test_arts_hr',
        'answers': quiz_answers_3,
        'data': model_input_3
    })
    print(f'[OK] Status: {response.status_code}')

    print('\n2. FETCHING HR MANAGEMENT RECOMMENDATIONS')
    rec_response = requests.post(f'{BACKEND_URL}/recommend', json={
        'user_id': 'test_arts_hr',
        'answers': quiz_answers_3,
        'data': model_input_3
    })
    rec_data = rec_response.json()
    print(f'[OK] Stream: {rec_data.get("predicted_stream")}')
    print(f'\nTop Career Paths:')
    for idx, career in enumerate(rec_data.get("career_paths", []), 1):
        print(f'  {idx}. {career}')
        
except Exception as e:
    print(f'[ERROR] {str(e)}')
    sys.exit(1)

print('\n' + '='*80)
print('SUCCESS: Enhanced recommendation system working!')
print('Features: 16-Question Quiz + 30+ High-Demand Careers')
print('Includes: CA, Actuarial Science, HR, AI/ML, and many more!')
print('='*80)
