#!/usr/bin/env python3
"""Test complete recommendations flow with colleges"""

import requests
import json

BACKEND_URL = 'http://localhost:8000'

print('='*80)
print('TESTING FULL RECOMMENDATIONS FLOW')
print('='*80)

# Test data matching 11-question quiz
quiz_answers = {
    'q1_favorite_subject': 'Mathematics',
    'q2_math_performance': 'Good',
    'q3_science_performance': 'Good',
    'q4_logic_reasoning': 'Yes',
    'q5_creativity': 'Sometimes',
    'q6_data_analysis': 'Yes',
    'q7_interests': 'business_finance',
    'q8_work_preference': 'entrepreneurship',
    'q9_salary_goals': 'high_earner',
    'q10_higher_studies': 'Yes',
    'q11_location': 'anywhere'
}

model_input = {
    'math_score': 70,
    'science_score': 65,
    'logical_reasoning': 80,
    'creativity': 72,
    'interests': 'business_finance',
    'location_preference': 'anywhere'
}

# Step 1: Submit Quiz
print('\n1. SUBMITTING QUIZ DATA')
print('-'*80)
quiz_response = requests.post(f'{BACKEND_URL}/quiz', json={
    'user_id': 'test_user_001',
    'answers': quiz_answers,
    'data': model_input
})
print(f'Status: {quiz_response.status_code}')
print(f'Response: {quiz_response.json()}')

# Step 2: Get Recommendations
print('\n2. FETCHING RECOMMENDATIONS')
print('-'*80)
rec_response = requests.post(f'{BACKEND_URL}/recommend', json={
    'user_id': 'test_user_001',
    'answers': quiz_answers,
    'data': model_input
})
print(f'Status: {rec_response.status_code}')
rec_data = rec_response.json()
print(f'Predicted Stream: {rec_data.get("predicted_stream")}')
print(f'Courses: {rec_data.get("courses", [])}')
print(f'Career Paths: {rec_data.get("career_paths", [])}')

# Step 3: Get Location-Based Colleges
print('\n3. FETCHING COLLEGES BY STREAM & LOCATION')
print('-'*80)
stream = rec_data.get('predicted_stream', 'Science')
location_pref = 'anywhere'
colleges_response = requests.get(f'{BACKEND_URL}/colleges/recommended', params={
    'stream': stream,
    'location_preference': location_pref
})
print(f'Status: {colleges_response.status_code}')
colleges_data = colleges_response.json()
print(f'Stream: {colleges_data.get("stream")}')
print(f'Location Preference: {colleges_data.get("location_preference")}')
print(f'Total Colleges: {colleges_data.get("total", 0)}')
colleges = colleges_data.get('colleges', [])
if colleges:
    print(f'\nTop 3 Colleges:')
    for i, college in enumerate(colleges[:3], 1):
        print(f'  {i}. {college.get("name")} ({college.get("location")})')
        print(f'     Rating: {college.get("rating", "N/A")}')
        print(f'     Specialties: {college.get("specialties", [])}')

print('\n' + '='*80)
print('✓ FULL RECOMMENDATIONS FLOW TEST COMPLETED')
print('='*80)
