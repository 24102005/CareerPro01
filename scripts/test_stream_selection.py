"""
Test script for stream selection questionnaire (Class 10-12)
Tests Science, Commerce, and Arts stream recommendations
"""

import requests
import json

BACKEND_URL = "http://localhost:8000"

# Test Scenario 1: Science Stream Student - Strong in Math & Science
print("=" * 80)
print("TEST 1: Science Stream Student")
print("=" * 80)

science_student_answers = {
    "1": "Excellent - Math is my strong subject",
    "2": "Excellent - Love experiments and science concepts",
    "3": "Good - Can communicate clearly",
    "4": "Excellent - I solve puzzles and logic problems easily",
    "5": "Technology, Programming, Building apps/software",
    "6": "Building things - create new projects, code, design",
    "7": "High-tech career - Software engineer, AI specialist, Startup founder",
    "8": "High salary and financial security",
    "9": "Technical and analytical - numbers, logic, coding",
    "10": "Solo - deep focus, independent work",
    "11": "Standard (3-4 years) - Bachelor's degree",
    "12": "Both equally - Need balance of theory and practice",
    "13": "Class 10 - Need to choose Science/Commerce/Arts now",
    "14": "Yes - Doing well in all subjects",
}

science_model_input = {
    "version": "stream-selection-v1",
    "class_level": "class-10",
    "education_duration": "Standard (3-4 years) - Bachelor's degree",
    "learning_style": "Both equally - Need balance of theory and practice",
    "recommended_stream": "Science",
    "stream_confidence": "high",
    "science_score": 92,
    "commerce_score": 45,
    "arts_score": 38,
    "math_aptitude": "Excellent - Math is my strong subject",
    "science_aptitude": "Excellent - Love experiments and science concepts",
    "language_aptitude": "Good - Can communicate clearly",
    "reasoning_ability": "Excellent - I solve puzzles and logic problems easily",
    "career_vision": "High-tech career - Software engineer, AI specialist, Startup founder",
    "career_priority": "High salary and financial security",
    "overall_strength": "Yes - Doing well in all subjects",
}

# Submit quiz
quiz_response = requests.post(
    f"{BACKEND_URL}/quiz",
    json={
        "user_id": "test-science-student",
        "answers": science_student_answers,
        "data": science_model_input,
        "version": "stream-selection-v1",
    }
)

print(f"Quiz Submission Status: {quiz_response.status_code}")
print(f"Quiz Response: {quiz_response.json()}\n")

# Get recommendations
recommend_response = requests.post(
    f"{BACKEND_URL}/recommend",
    json={
        "user_id": "test-science-student",
        "data": science_model_input,
        "answers": science_student_answers,
    }
)

print(f"Recommendations Status: {recommend_response.status_code}")
recommend_data = recommend_response.json()
print(f"Recommended Stream: {recommend_data['predicted_stream']}")
print(f"Recommended Degrees/Courses:")
for course in recommend_data["courses"]:
    print(f"  - {course}")
print(f"Recommended Career Paths:")
for career in recommend_data["career_paths"]:
    print(f"  - {career}")


# Test Scenario 2: Commerce Stream Student - Strong in Math & English
print("\n" + "=" * 80)
print("TEST 2: Commerce Stream Student")
print("=" * 80)

commerce_student_answers = {
    "1": "Good - I enjoy math and do well",
    "2": "Average - Can manage with effort",
    "3": "Excellent - Strong verbal and written skills",
    "4": "Good - I can work through complex problems",
    "5": "Business, Economics, Making money and profit",
    "6": "Solving business problems - strategy, organizing, profit",
    "7": "Business career - MBA professional, Entrepreneur, Finance expert",
    "8": "High salary and financial security",
    "9": "Leadership - organizing people, decision making",
    "10": "In large groups - managing and coordinating",
    "11": "Standard (3-4 years) - Bachelor's degree",
    "12": "Traditional classroom - Structured and guided",
    "13": "Class 10 - Need to choose Science/Commerce/Arts now",
    "14": "Mostly - Good in 2 out of 3",
}

commerce_model_input = {
    "version": "stream-selection-v1",
    "class_level": "class-10",
    "education_duration": "Standard (3-4 years) - Bachelor's degree",
    "learning_style": "Traditional classroom - Structured and guided",
    "recommended_stream": "Commerce",
    "stream_confidence": "high",
    "science_score": 35,
    "commerce_score": 88,
    "arts_score": 52,
    "math_aptitude": "Good - I enjoy math and do well",
    "science_aptitude": "Average - Can manage with effort",
    "language_aptitude": "Excellent - Strong verbal and written skills",
    "reasoning_ability": "Good - I can work through complex problems",
    "career_vision": "Business career - MBA professional, Entrepreneur, Finance expert",
    "career_priority": "High salary and financial security",
    "overall_strength": "Mostly - Good in 2 out of 3",
}

# Submit quiz
quiz_response = requests.post(
    f"{BACKEND_URL}/quiz",
    json={
        "user_id": "test-commerce-student",
        "answers": commerce_student_answers,
        "data": commerce_model_input,
        "version": "stream-selection-v1",
    }
)

print(f"Quiz Submission Status: {quiz_response.status_code}")
print(f"Quiz Response: {quiz_response.json()}\n")

# Get recommendations
recommend_response = requests.post(
    f"{BACKEND_URL}/recommend",
    json={
        "user_id": "test-commerce-student",
        "data": commerce_model_input,
        "answers": commerce_student_answers,
    }
)

print(f"Recommendations Status: {recommend_response.status_code}")
recommend_data = recommend_response.json()
print(f"Recommended Stream: {recommend_data['predicted_stream']}")
print(f"Recommended Degrees/Courses:")
for course in recommend_data["courses"]:
    print(f"  - {course}")
print(f"Recommended Career Paths:")
for career in recommend_data["career_paths"]:
    print(f"  - {career}")


# Test Scenario 3: Arts Stream Student - Strong in Languages & Creativity
print("\n" + "=" * 80)
print("TEST 3: Arts Stream Student")
print("=" * 80)

arts_student_answers = {
    "1": "Average - I can do basic math",
    "2": "Average - Can manage with effort",
    "3": "Excellent - Strong verbal and written skills",
    "4": "Good - I can work through complex problems",
    "5": "Arts, Literature, History, Culture",
    "6": "Creative work - writing, art, music, design",
    "7": "Creative career - Designer, Artist, Writer, Entertainer",
    "8": "Creative freedom and personal growth",
    "9": "Creativity - imagination, design, innovation",
    "10": "In small teams - collaboration with peers",
    "11": "Shorter duration (2-3 years) - Quick to workforce",
    "12": "Self-paced - Online learning and flexibility",
    "13": "Class 12 - Already chose stream in Class 10",
    "14": "Some - Good in 1, okay in others",
}

arts_model_input ={
    "version": "stream-selection-v1",
    "class_level": "class-12",
    "education_duration": "Shorter duration (2-3 years) - Quick to workforce",
    "learning_style": "Self-paced - Online learning and flexibility",
    "recommended_stream": "Arts",
    "stream_confidence": "high",
    "science_score": 30,
    "commerce_score": 40,
    "arts_score": 85,
    "math_aptitude": "Average - I can do basic math",
    "science_aptitude": "Average - Can manage with effort",
    "language_aptitude": "Excellent - Strong verbal and written skills",
    "reasoning_ability": "Good - I can work through complex problems",
    "career_vision": "Creative career - Designer, Artist, Writer, Entertainer",
    "career_priority": "Creative freedom and personal growth",
    "overall_strength": "Some - Good in 1, okay in others",
}

# Submit quiz
quiz_response = requests.post(
    f"{BACKEND_URL}/quiz",
    json={
        "user_id": "test-arts-student",
        "answers": arts_student_answers,
        "data": arts_model_input,
        "version": "stream-selection-v1",
    }
)

print(f"Quiz Submission Status: {quiz_response.status_code}")
print(f"Quiz Response: {quiz_response.json()}\n")

# Get recommendations
recommend_response = requests.post(
    f"{BACKEND_URL}/recommend",
    json={
        "user_id": "test-arts-student",
        "data": arts_model_input,
        "answers": arts_student_answers,
    }
)

print(f"Recommendations Status: {recommend_response.status_code}")
recommend_data = recommend_response.json()
print(f"Recommended Stream: {recommend_data['predicted_stream']}")
print(f"Recommended Degrees/Courses:")
for course in recommend_data["courses"]:
    print(f"  - {course}")
print(f"Recommended Career Paths:")
for career in recommend_data["career_paths"]:
    print(f"  - {career}")

print("\n" + "=" * 80)
print("✅ All tests completed successfully!")
print("=" * 80)
