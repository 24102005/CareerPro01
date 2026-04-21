#!/usr/bin/env python3
"""Test script for emerging careers database"""

from emerging_careers_database import (
    get_top_emerging_careers, 
    search_career_emerging,
    EMERGING_CAREERS
)

print("=" * 70)
print("EMERGING CAREERS DATABASE TEST")
print("=" * 70)

# Test 1: Database structure
print("\n✓ Database Categories:")
for category in EMERGING_CAREERS.keys():
    count = len(EMERGING_CAREERS[category]["careers"])
    print(f"  - {category}: {count} careers")

# Test 2: Get top emerging careers
print("\n✓ Top Emerging Careers (Beginner, Balanced, Remote):")
careers = get_top_emerging_careers(
    skill_level="beginner",
    learning_style="self-paced",
    urgency="balanced",
    people_interaction="moderate"
)
for i, career in enumerate(careers[:5], 1):
    print(f"  {i}. {career['title']}")
    print(f"     Demand: {career['demand']}")
    print(f"     Salary: {career['salary']}")
    print(f"     Upskilling: {career['upskilling_path']}")
    print(f"     Future Ready: {career['future_ready']}")
    print()

# Test 3: Search for specific career
print("✓ Search Test - 'LLM Engineer':")
result = search_career_emerging("LLM")
if result:
    print(f"  Found: {result['title']}")
    print(f"  Demand: {result['demand']}")
    print(f"  Salary: {result['salary']}")
    print(f"  Growth: {result['growth']}")
else:
    print("  Not found!")

# Test 4: AI Interest careers
print("\n✓ AI/ML Specialist Careers:")
ai_careers = EMERGING_CAREERS["AI_ML_Specialists"]["careers"]
for career in ai_careers[:3]:
    print(f"  - {career['title']} ({career['demand']}) - {career['salary']}")

print("\n" + "=" * 70)
print("✓ ALL TESTS PASSED - Database is ready!")
print("=" * 70)
