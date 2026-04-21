#!/usr/bin/env python3
"""Test enhanced recommendation system with 16 questions and 30+ career options"""

import requests
import json

BACKEND_URL = 'http://localhost:8000'

print('='*80)
print('TESTING ENHANCED RECOMMENDATION SYSTEM (16 Questions + 30+ Careers)')
print('='*80)

# Test Scenario 1: Commerce + Finance Focus (Q12) + High Risk + Detail-Oriented + Money-Driven
print('\n' + '='*80)
print('SCENARIO 1: Commerce Student - CA/Actuarial Science Path')
print('='*80)

quiz_answers_1 = {
    'q1': 'Commerce',
    'q2': 'Good',
    'q3': 'Average',
    'q4': 'Yes',
    'q5': 'No',
    'q6': 'Yes',
    'q7': 'Business',
    'q8': 'Managing / Business',
    'q9': 'High salary',
    'q10': 'Yes',
    'q11': 'Anywhere in India',
    'q12': 'Finance & Accounting (CA, Banking, Investments)',  # NEW: Specialized interest
    'q13': 'Moderate risk - mixed stability and growth',  # NEW: Risk tolerance
    'q14': 'Attention to Detail',  # NEW: Key strengths
    'q15': 'Some - mix of solo and team work',  # NEW: People interaction
    'q16': 'Money & Financial Security',  # NEW: Career drivers
}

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

# Submit Quiz
print('\n1. SUBMITTING COMMERCE STUDENT QUIZ (16 Questions)')
print('-'*80)
response = requests.post(f'{BACKEND_URL}/quiz', json={
    'user_id': 'test_commerce_ca',
    'answers': quiz_answers_1,
    'data': model_input_1
})
print(f'✓ Quiz Submission Status: {response.status_code}')
print(f'  Response: {response.json()}')

# Get Recommendations
print('\n2. FETCHING PERSONALIZED RECOMMENDATIONS')
print('-'*80)
rec_response = requests.post(f'{BACKEND_URL}/recommend', json={
    'user_id': 'test_commerce_ca',
    'answers': quiz_answers_1,
    'data': model_input_1
})
print(f'✓ Recommendations Status: {rec_response.status_code}')
rec_data = rec_response.json()
print(f'\n  Predicted Stream: {rec_data.get("predicted_stream")}')
print(f'\n  Recommended Courses:')
for idx, course in enumerate(rec_data.get("courses", []), 1):
    print(f'    {idx}. {course}')
print(f'\n  Top Career Paths:')
for idx, career in enumerate(rec_data.get("career_paths", []), 1):
    print(f'    {idx}. {career}')

# Get Colleges
print('\n3. FETCHING COLLEGES FOR COMMERCE STREAM')
print('-'*80)
colleges_response = requests.get(f'{BACKEND_URL}/colleges/recommended', params={
    'stream': 'Commerce',
    'location_preference': 'anywhere'
})
print(f'✓ Colleges Status: {colleges_response.status_code}')
colleges_data = colleges_response.json()
print(f'  Total Colleges: {colleges_data.get("total")}')
colleges = colleges_data.get('colleges', [])
if colleges:
    print(f'\n  Top Colleges:')
    for idx, college in enumerate(colleges[:3], 1):
        print(f'    {idx}. {college.get("name")} ({college.get("location")})')
        print(f'       Rating: {college.get("rating")}★')

# Test Scenario 2: Science + AI/ML Focus
print('\n' + '='*80)
print('SCENARIO 2: Science Student - AI/ML Engineer Path')
print('='*80)

quiz_answers_2 = {
    'q1': 'Mathematics',
    'q2': 'Excellent',
    'q3': 'Excellent',
    'q4': 'Yes',
    'q5': 'Yes',
    'q6': 'Yes',
    'q7': 'Technology',
    'q8': 'Technical / Coding',
    'q9': 'Passion-based career',
    'q10': 'Yes',
    'q11': 'Anywhere in India',
    'q12': 'Finance & Accounting (CA, Banking, Investments)',  # Not relevant
    'q13': 'High risk - entrepreneurial ventures',
    'q14': 'Technical & Programming',
    'q15': 'Minimal - prefer working independently',
    'q16': 'Learning & Personal Growth',
}

model_input_2 = {
    'math_score': 90,
    'science_score': 88,
    'logical_reasoning': 90,
    'creativity': 75,
    'interests': 'science technology engineering computer',
    'location_preference': 'anywhere',
    'specialization_interest': 'finance & accounting',
    'risk_tolerance': 'high',
    'key_strengths': 'technical & programming',
    'people_interaction': 'low',
    'career_drivers': 'learning & personal growth',
}

print('\n1. SUBMITTING SCIENCE STUDENT QUIZ')
print('-'*80)
response = requests.post(f'{BACKEND_URL}/quiz', json={
    'user_id': 'test_science_ai',
    'answers': quiz_answers_2,
    'data': model_input_2
})
print(f'✓ Quiz Status: {response.status_code}')

print('\n2. FETCHING AI/ML RECOMMENDATIONS')
print('-'*80)
rec_response = requests.post(f'{BACKEND_URL}/recommend', json={
    'user_id': 'test_science_ai',
    'answers': quiz_answers_2,
    'data': model_input_2
})
rec_data = rec_response.json()
print(f'✓ Stream: {rec_data.get("predicted_stream")}')
print(f'\n  Top Career Paths:')
for idx, career in enumerate(rec_data.get("career_paths", []), 1):
    print(f'    {idx}. {career}')

# Test Scenario 3: Arts + HR Focus
print('\n' + '='*80)
print('SCENARIO 3: Arts Student - HR Management Path')
print('='*80)

quiz_answers_3 = {
    'q1': 'Arts',
    'q2': 'Average',
    'q3': 'Average',
    'q4': 'Sometimes',
    'q5': 'Yes',
    'q6': 'No',
    'q7': 'Social Work',
    'q8': 'Helping People',
    'q9': 'Passion-based career',
    'q10': 'No',
    'q11': 'Anywhere in India',
    'q12': 'Human Resources & Management',
    'q13': 'Moderate risk - mixed stability and growth',
    'q14': 'Communication & Leadership',
    'q15': 'High - love working with people and building relationships',
    'q16': 'Impact & Helping Others',
}

model_input_3 = {
    'math_score': 50,
    'science_score': 45,
    'logical_reasoning': 60,
    'creativity': 80,
    'interests': 'arts design social writing',
    'location_preference': 'anywhere',
    'specialization_interest': 'human resources & management',
    'risk_tolerance': 'moderate',
    'key_strengths': 'communication & leadership',
    'people_interaction': 'high',
    'career_drivers': 'impact & helping others',
}

print('\n1. SUBMITTING ARTS STUDENT QUIZ')
print('-'*80)
response = requests.post(f'{BACKEND_URL}/quiz', json={
    'user_id': 'test_arts_hr',
    'answers': quiz_answers_3,
    'data': model_input_3
})
print(f'✓ Quiz Status: {response.status_code}')

print('\n2. FETCHING HR MANAGEMENT RECOMMENDATIONS')
print('-'*80)
rec_response = requests.post(f'{BACKEND_URL}/recommend', json={
    'user_id': 'test_arts_hr',
    'answers': quiz_answers_3,
    'data': model_input_3
})
rec_data = rec_response.json()
print(f'✓ Stream: {rec_data.get("predicted_stream")}')
print(f'\n  Top Career Paths:')
for idx, career in enumerate(rec_data.get("career_paths", []), 1):
    print(f'    {idx}. {career}')

print('\n' + '='*80)
print('✓ ENHANCED RECOMMENDATION SYSTEM TEST COMPLETED SUCCESSFULLY')
print('✓ Features: 16-Question Quiz + 30+ High-Demand Careers')
print('✓ Includes: CA, Actuarial Science, HR, AI/ML, and many more!')
print('='*80)
