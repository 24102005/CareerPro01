"""
Stream & Degree Selection Database for Class 10-12 Students (Indian Education System)
This database helps students choose the right stream and degree based on their aptitude and interests.
"""

# Science Stream Degrees
SCIENCE_DEGREES = {
    "Engineering": {
        "courses": [
            {
                "name": "B.Tech Computer Science & Engineering (CSE)",
                "duration": "4 years",
                "difficulty": "High",
                "subjects_needed": ["Mathematics", "Physics", "Chemistry"],
                "skills": ["Programming", "Problem-solving", "Logical thinking"],
                "careers": [
                    "Software Developer",
                    "AI/ML Engineer",
                    "Cybersecurity Specialist",
                    "Data Scientist",
                    "DevOps Engineer",
                    "Cloud Engineer",
                    "Full-stack Developer"
                ],
                "companies": ["TCS", "Infosys", "Google", "Amazon", "Microsoft", "Samsung", "Adobe"],
                "salary_range": "₹6-50 LPA",
                "job_market": "Very High - Critical shortage"
            },
            {
                "name": "B.Tech Electrical Engineering",
                "duration": "4 years",
                "difficulty": "High",
                "subjects_needed": ["Mathematics", "Physics", "Chemistry"],
                "skills": ["Circuit design", "Problem-solving", "Technical knowledge"],
                "careers": [
                    "Power Systems Engineer",
                    "Electrical Design Engineer",
                    "Energy Consultant",
                    "Industrial Automation Engineer",
                    "Control Systems Engineer"
                ],
                "companies": ["Siemens", "ABB", "L&T", "NTPC", "Reliance", "BHEL"],
                "salary_range": "₹5-30 LPA",
                "job_market": "High"
            },
            {
                "name": "B.Tech Civil Engineering",
                "duration": "4 years",
                "difficulty": "High",
                "subjects_needed": ["Mathematics", "Physics", "Chemistry"],
                "skills": ["Design", "Project management", "Technical knowledge"],
                "careers": [
                    "Civil Engineer",
                    "Structural Engineer",
                    "Project Manager",
                    "Urban Planner",
                    "Construction Manager"
                ],
                "companies": ["L&T", "Tata Steel", "Larsen & Toubro", "ONGC", "NTPC"],
                "salary_range": "₹4-25 LPA",
                "job_market": "Moderate - Growing"
            },
            {
                "name": "B.Tech Mechanical Engineering",
                "duration": "4 years",
                "difficulty": "High",
                "subjects_needed": ["Mathematics", "Physics", "Chemistry"],
                "skills": ["Design", "Thermodynamics", "Problem-solving"],
                "careers": [
                    "Mechanical Design Engineer",
                    "Manufacturing Engineer",
                    "Automobile Engineer",
                    "Thermal Engineer",
                    "Robotics Engineer"
                ],
                "companies": ["Maruti Suzuki", "Hero MotoCorp", "Bajaj", "Mumbai Aerospace", "Godrej"],
                "salary_range": "₹5-28 LPA",
                "job_market": "Moderate"
            },
            {
                "name": "B.Tech Electronics & Communication Engineering",
                "duration": "4 years",
                "difficulty": "High",
                "subjects_needed": ["Mathematics", "Physics", "Chemistry"],
                "skills": ["Circuit design", "Digital systems", "Communication theory"],
                "careers": [
                    "Electronics Design Engineer",
                    "Telecom Engineer",
                    "VLSI Engineer",
                    "IoT Developer",
                    "Signal Processing Engineer"
                ],
                "companies": ["Qualcomm", "Intel", "Samsung", "Sony", "Motorola"],
                "salary_range": "₹6-35 LPA",
                "job_market": "High"
            }
        ]
    },
    "Medicine & Health": {
        "courses": [
            {
                "name": "MBBS (Bachelor of Medicine, Bachelor of Surgery)",
                "duration": "5.5 years",
                "difficulty": "Very High",
                "subjects_needed": ["Biology", "Physics", "Chemistry"],
                "skills": ["Analytical", "Patient care", "Laboratory work"],
                "careers": [
                    "General Physician",
                    "Surgeon",
                    "Cardiologist",
                    "Pediatrician",
                    "Psychiatrist",
                    "Medical Researcher"
                ],
                "companies": ["Hospitals", "Medical colleges", "Research institutes"],
                "salary_range": "₹5-50 LPA",
                "job_market": "Very High - Always in demand"
            },
            {
                "name": "BDS (Bachelor of Dental Surgery)",
                "duration": "4 years",
                "difficulty": "High",
                "subjects_needed": ["Biology", "Physics", "Chemistry"],
                "skills": ["Manual dexterity", "Patient care", "Attention to detail"],
                "careers": [
                    "General Dentist",
                    "Orthodontist",
                    "Dental Surgeon",
                    "Periodontist"
                ],
                "companies": ["Dental clinics", "Hospitals", "Research labs"],
                "salary_range": "₹3-20 LPA",
                "job_market": "Moderate - Growing demand"
            },
            {
                "name": "B.Sc Nursing",
                "duration": "4 years",
                "difficulty": "Moderate-High",
                "subjects_needed": ["Biology", "Physics", "Chemistry"],
                "skills": ["Patient care", "Empathy", "Medical knowledge"],
                "careers": [
                    "Hospital Nurse",
                    "ICU Nurse",
                    "Public Health Nurse",
                    "Research Nurse"
                ],
                "companies": ["Hospitals", "Clinics", "NGOs", "Healthcare centers"],
                "salary_range": "₹2.5-15 LPA",
                "job_market": "Very High - Critical shortage"
            }
        ]
    },
    "Science & Research": {
        "courses": [
            {
                "name": "B.Sc Physics",
                "duration": "3 years",
                "difficulty": "High",
                "subjects_needed": ["Physics", "Mathematics", "Chemistry"],
                "skills": ["Analytical thinking", "Experimentation", "Mathematical modeling"],
                "careers": [
                    "Research Scientist",
                    "College Professor",
                    "Astrophysicist",
                    "Nuclear Physicist",
                    "Medical Physicist"
                ],
                "companies": ["ISRO", "BARC", "Labs", "Universities"],
                "salary_range": "₹3.5-20 LPA",
                "job_market": "Moderate - Research focused"
            },
            {
                "name": "B.Sc Chemistry",
                "duration": "3 years",
                "difficulty": "High",
                "subjects_needed": ["Chemistry", "Mathematics", "Physics"],
                "skills": ["Laboratory work", "Analysis", "Problem-solving"],
                "careers": [
                    "Pharmaceutical Chemist",
                    "Analytical Chemist",
                    "Research Scientist",
                    "Quality Control Engineer",
                    "Environmental Scientist"
                ],
                "companies": ["Pharma companies", "Research labs", "Chemical industries"],
                "salary_range": "₹3.5-18 LPA",
                "job_market": "Moderate - Growing"
            },
            {
                "name": "B.Sc Biology/Life Sciences",
                "duration": "3 years",
                "difficulty": "Moderate-High",
                "subjects_needed": ["Biology", "Chemistry", "Physics"],
                "skills": ["Laboratory work", "Research", "Observation"],
                "careers": [
                    "Microbiologist",
                    "Geneticist",
                    "Biotechnologist",
                    "Environmental Scientist",
                    "Lab Technician"
                ],
                "companies": ["Pharma", "Biotech firms", "Research institutes", "Hospitals"],
                "salary_range": "₹2.5-15 LPA",
                "job_market": "Moderate - Biotech sector growing"
            }
        ]
    }
}

# Commerce Stream Degrees
COMMERCE_DEGREES = {
    "Business & Management": {
        "courses": [
            {
                "name": "B.Com (Bachelor of Commerce)",
                "duration": "3 years",
                "difficulty": "Moderate",
                "subjects_needed": ["Accounting", "Economics", "Business Studies"],
                "skills": ["Analytical", "Number handling", "Business acumen"],
                "careers": [
                    "Chartered Accountant (CA)",
                    "Auditor",
                    "Tax Consultant",
                    "Cost Accountant",
                    "Financial Analyst"
                ],
                "companies": ["Consulting firms", "Banks", "Accounting firms", "Multinational companies"],
                "salary_range": "₹4-30 LPA",
                "job_market": "High - Steady demand"
            },
            {
                "name": "BBA (Bachelor of Business Administration)",
                "duration": "3 years",
                "difficulty": "Moderate",
                "subjects_needed": ["Business Studies", "Economics", "Accounting"],
                "skills": ["Leadership", "Communication", "Strategic thinking"],
                "careers": [
                    "Management Consultant",
                    "Business Analyst",
                    "Marketing Manager",
                    "HR Manager",
                    "Operations Manager",
                    "Project Manager"
                ],
                "companies": ["Deloitte", "Accenture", "McKinsey", "Fortune 500 companies", "Startups"],
                "salary_range": "₹5-40 LPA",
                "job_market": "Very High - Competitive but rewarding"
            },
            {
                "name": "B.Com Honors (Specialized)",
                "duration": "3 years",
                "difficulty": "Moderate-High",
                "subjects_needed": ["Accounting", "Economics", "Business Studies"],
                "skills": ["Deep accounting knowledge", "Strategic planning", "Analysis"],
                "careers": [
                    "Senior Accountant",
                    "Financial Controller",
                    "Investment Banker",
                    "Risk Manager",
                    "Corporate Advisor"
                ],
                "companies": ["Major banks", "Consulting firms", "MNCs", "Investment firms"],
                "salary_range": "₹5-50 LPA",
                "job_market": "High - Opens premium opportunities"
            }
        ]
    },
    "Finance & Banking": {
        "courses": [
            {
                "name": "Bachelor of Finance",
                "duration": "3-4 years",
                "difficulty": "High",
                "subjects_needed": ["Mathematics", "Economics", "Accounting"],
                "skills": ["Mathematical", "Analytic", "Market awareness"],
                "careers": [
                    "Investment Banker",
                    "Financial Analyst",
                    "Stock Broker",
                    "Portfolio Manager",
                    "Risk Analyst"
                ],
                "companies": ["Goldman Sachs", "Citi", "ICICI", "HDFC", "NSE", "BSE"],
                "salary_range": "₹6-60 LPA",
                "job_market": "High - Finance sector booming"
            }
        ]
    },
    "Economics & Law": {
        "courses": [
            {
                "name": "B.A. Economics",
                "duration": "3 years",
                "difficulty": "Moderate-High",
                "subjects_needed": ["Economics", "Mathematics", "Accounts"],
                "skills": ["Analytical", "Data interpretation", "Logical thinking"],
                "careers": [
                    "Economist",
                    "Policy Analyst",
                    "Research Economist",
                    "Data Analyst",
                    "Government official"
                ],
                "companies": ["Government agencies", "Think tanks", "Research institutes", "Banks"],
                "salary_range": "₹3-25 LPA",
                "job_market": "Moderate - Growing"
            },
            {
                "name": "B.A. LLB (Law)",
                "duration": "5 years",
                "difficulty": "High",
                "subjects_needed": ["English", "General knowledge", "Logical thinking"],
                "skills": ["Argumentation", "Research", "Legal knowledge"],
                "careers": [
                    "Lawyer",
                    "Judge",
                    "Legal Consultant",
                    "Corporate Counsel",
                    "Legal Advisor"
                ],
                "companies": ["Law firms", "Courts", "Corporations", "Government"],
                "salary_range": "₹3-100+ LPA",
                "job_market": "High - Depends on specialization"
            }
        ]
    }
}

# Arts Stream Degrees
ARTS_DEGREES = {
    "Humanities & Social Sciences": {
        "courses": [
            {
                "name": "B.A. English Literature",
                "duration": "3 years",
                "difficulty": "Moderate",
                "subjects_needed": ["English", "History", "Politics"],
                "skills": ["Communication", "Analytical", "Research"],
                "careers": [
                    "Professor",
                    "Writer",
                    "Journalist",
                    "Editor",
                    "Content Creator",
                    "Publishing professional"
                ],
                "companies": ["Media houses", "Publishing firms", "Educational institutions", "NGOs"],
                "salary_range": "₹2.5-20 LPA",
                "job_market": "Moderate - Competitive"
            },
            {
                "name": "B.A. History",
                "duration": "3 years",
                "difficulty": "Moderate",
                "subjects_needed": ["History", "Geography", "Politics"],
                "skills": ["Research", "Analysis", "Communication"],
                "careers": [
                    "Historian",
                    "Museum Curator",
                    "Research Scholar",
                    "Professor",
                    "Cultural Advisor",
                    "Documentary maker"
                ],
                "companies": ["Museums", "Universities", "Cultural organizations", "Government"],
                "salary_range": "₹2.5-18 LPA",
                "job_market": "Moderate - Niche field"
            },
            {
                "name": "B.A. Psychology",
                "duration": "3 years",
                "difficulty": "Moderate",
                "subjects_needed": ["Psychology", "Sociology", "Practical work"],
                "skills": ["Empathy", "Observation", "Counseling"],
                "careers": [
                    "Clinical Psychologist",
                    "Counselor",
                    "HR Professional",
                    "Researcher",
                    "Child Psychologist",
                    "Organizational Psychologist"
                ],
                "companies": ["Hospitals", "Schools", "Corporates", "NGOs", "Clinics"],
                "salary_range": "₹2.5-25 LPA",
                "job_market": "Growing - Mental health awareness increasing"
            }
        ]
    },
    "Design & Creative": {
        "courses": [
            {
                "name": "B.Des (Bachelor of Design)",
                "duration": "4 years",
                "difficulty": "High",
                "subjects_needed": ["Art", "General knowledge", "Creative thinking"],
                "skills": ["Creativity", "Design software", "Innovation"],
                "careers": [
                    "UI/UX Designer",
                    "Graphic Designer",
                    "Product Designer",
                    "Fashion Designer",
                    "Interior Designer",
                    "Brand Designer"
                ],
                "companies": ["Tech companies", "Design studios", "Advertising agencies", "Fashion brands"],
                "salary_range": "₹3-30 LPA",
                "job_market": "High - Growing in tech and creative sectors"
            },
            {
                "name": "B.A. Fine Arts",
                "duration": "3 years",
                "difficulty": "Moderate",
                "subjects_needed": ["Art", "Creativity", "Art history"],
                "skills": ["Artistic", "Creative", "Technical art skills"],
                "careers": [
                    "Artist",
                    "Art Teacher",
                    "Art Curator",
                    "Filmmaker",
                    "Animator",
                    "Art Therapist"
                ],
                "companies": ["Art galleries", "Film industry", "Training institutes", "Digital media"],
                "salary_range": "₹1.5-20 LPA",
                "job_market": "Moderate - More opportunities in digital media"
            }
        ]
    },
    "Education & Coaching": {
        "courses": [
            {
                "name": "B.A. Teacher Education / B.Ed",
                "duration": "4 years",
                "difficulty": "Moderate",
                "subjects_needed": ["Any subject + Pedagogy"],
                "skills": ["Communication", "Patience", "Subject knowledge"],
                "careers": [
                    "School Teacher",
                    "College Professor",
                    "Educational Consultant",
                    "Curriculum Developer",
                    "Online Educator"
                ],
                "companies": ["Schools", "Colleges", "EdTech platforms", "Coaching centers"],
                "salary_range": "₹2.5-25 LPA",
                "job_market": "Stable - Always in demand"
            }
        ]
    }
}

def get_stream_recommendation(user_profile):
    """
    Recommend stream based on user aptitude and interests
    
    user_profile = {
        'math_aptitude': 0-10,
        'science_aptitude': 0-10,
        'language_aptitude': 0-10,
        'reasoning_ability': 0-10,
        'creative_thinking': 0-10,
        'interest_tech': True/False,
        'interest_medicine': True/False,
        'interest_business': True/False,
        'interest_law': True/False,
        'interest_arts': True/False,
        'career_preference': 'high_salary' / 'stable_job' / 'creative' / 'social_impact',
        'study_effort': 'high' / 'medium' / 'low'
    }
    """
    
    science_score = 0
    commerce_score = 0
    arts_score = 0
    
    # Science scoring
    if user_profile.get('math_aptitude', 0) >= 7:
        science_score += 30
    if user_profile.get('science_aptitude', 0) >= 7:
        science_score += 30
    if user_profile.get('reasoning_ability', 0) >= 7:
        science_score += 20
    if user_profile.get('interest_tech') or user_profile.get('interest_medicine'):
        science_score += 20
    
    # Commerce scoring
    if user_profile.get('math_aptitude', 0) >= 6:
        commerce_score += 25
    if user_profile.get('reasoning_ability', 0) >= 6:
        commerce_score += 20
    if user_profile.get('interest_business') or user_profile.get('interest_law'):
        commerce_score += 30
    if user_profile.get('language_aptitude', 0) >= 6:
        commerce_score += 15
    if user_profile.get('career_preference') == 'high_salary':
        commerce_score += 10
    
    # Arts scoring
    if user_profile.get('language_aptitude', 0) >= 6:
        arts_score += 30
    if user_profile.get('creative_thinking', 0) >= 7:
        arts_score += 25
    if user_profile.get('interest_arts'):
        arts_score += 20
    if user_profile.get('career_preference') == 'creative':
        arts_score += 15
    if user_profile.get('reasoning_ability', 0) >= 5:
        arts_score += 10
    
    # Determine primary and secondary stream
    scores = {
        'Science': science_score,
        'Commerce': commerce_score,
        'Arts': arts_score
    }
    
    sorted_streams = sorted(scores.items(), key=lambda x: x[1], reverse=True)
    
    return {
        'recommended_stream': sorted_streams[0][0],
        'alternative_streams': [sorted_streams[1][0], sorted_streams[2][0]],
        'confidence': sorted_streams[0][1] - sorted_streams[1][1],
        'scores': scores
    }

def get_degrees_for_stream(stream):
    """Get all degree options for a selected stream"""
    if stream.lower() == 'science':
        return SCIENCE_DEGREES
    elif stream.lower() == 'commerce':
        return COMMERCE_DEGREES
    elif stream.lower() == 'arts':
        return ARTS_DEGREES
    return {}

def get_specific_degree(stream, category, course_index):
    """Get specific degree course details"""
    degrees = get_degrees_for_stream(stream)
    if category in degrees and course_index < len(degrees[category]['courses']):
        return degrees[category]['courses'][course_index]
    return None

def get_career_paths_for_degree(degree_name):
    """Get career paths for a specific degree"""
    # Search through all streams
    for stream_degrees in [SCIENCE_DEGREES, COMMERCE_DEGREES, ARTS_DEGREES]:
        for category, data in stream_degrees.items():
            for course in data['courses']:
                if course['name'] == degree_name:
                    return course.get('careers', [])
    return []

def search_degree(keyword):
    """Search for a degree course by keyword"""
    results = []
    for stream_name, stream_degrees in [('Science', SCIENCE_DEGREES), ('Commerce', COMMERCE_DEGREES), ('Arts', ARTS_DEGREES)]:
        for category, data in stream_degrees.items():
            for course in data['courses']:
                if keyword.lower() in course['name'].lower():
                    results.append({
                        'stream': stream_name,
                        'category': category,
                        'course': course
                    })
    return results

if __name__ == "__main__":
    # Test: Print all available degrees
    print("=== SCIENCE DEGREES ===")
    for category, data in SCIENCE_DEGREES.items():
        print(f"\n{category}:")
        for course in data['courses']:
            print(f"  - {course['name']} ({course['duration']})")
    
    print("\n=== COMMERCE DEGREES ===")
    for category, data in COMMERCE_DEGREES.items():
        print(f"\n{category}:")
        for course in data['courses']:
            print(f"  - {course['name']} ({course['duration']})")
    
    print("\n=== ARTS DEGREES ===")
    for category, data in ARTS_DEGREES.items():
        print(f"\n{category}:")
        for course in data['courses']:
            print(f"  - {course['name']} ({course['duration']})")
    
    # Test stream recommendation
    test_profile = {
        'math_aptitude': 8,
        'science_aptitude': 9,
        'language_aptitude': 6,
        'reasoning_ability': 8,
        'creative_thinking': 5,
        'interest_tech': True,
        'interest_medicine': False,
        'interest_business': False,
        'interest_law': False,
        'interest_arts': False,
        'career_preference': 'high_salary'
    }
    
    print(f"\n\nTest Stream Recommendation: {get_stream_recommendation(test_profile)}")
