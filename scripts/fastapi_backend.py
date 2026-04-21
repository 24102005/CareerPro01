"""
Simple FastAPI backend for CareerPro
Provides quiz, recommendation, and college APIs.
"""

from typing import Dict, List, Literal, Optional

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from sklearn.ensemble import RandomForestClassifier
import uvicorn

# Import the colleges dataset
from colleges_dataset import COLLEGES_DATABASE, get_colleges_for_recommendation, filter_colleges_by_course

# Import the enhanced careers database
from enhanced_careers_database import (
    get_recommended_careers,
    get_career_path_details,
    get_careers_by_stream,
)

# Import the emerging careers database
from emerging_careers_database import (
    get_top_emerging_careers,
    search_career_emerging,
    get_career_upskilling_plan,
)

# Import the stream & degrees database
from stream_degrees_database import (
    get_stream_recommendation,
    get_degrees_for_stream,
    get_specific_degree,
    get_career_paths_for_degree,
)


app = FastAPI(
    title="CareerPro Backend",
    description="Beginner-friendly FastAPI backend for quiz and recommendations",
    version="1.0.0",
)

# Allow frontend apps (Next.js on localhost:3000 and localhost:3001)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class QuizRequest(BaseModel):
    user_id: str
    answers: Dict[str, str]
    data: Optional["StudentData"] = None


class QuizResponse(BaseModel):
    success: bool
    message: str
    answer_count: int


class RecommendRequest(BaseModel):
    user_id: str
    data: Optional["StudentData"] = None
    answers: Dict[str, str] = Field(default_factory=dict)


class StudentData(BaseModel):
    # Original fields (for backward compatibility)
    math_score: int = Field(default=60, ge=0, le=100)
    science_score: int = Field(default=60, ge=0, le=100)
    logical_reasoning: int = Field(default=60, ge=0, le=100)
    creativity: int = Field(default=60, ge=0, le=100)
    interests: str = Field(default="technology")
    location_preference: str = Field(default="anywhere")
    
    # Old enhanced quiz fields (Q12-Q16)
    specialization_interest: str = Field(default="not specified")
    risk_tolerance: str = Field(default="moderate")
    key_strengths: str = Field(default="balanced")
    people_interaction: str = Field(default="moderate")
    career_drivers: str = Field(default="balanced")
    
    # New emerging careers questionnaire fields (v2)
    tech_interest: str = Field(default="")  # Q1: AI_ML, Cybersecurity_Cloud, etc.
    tech_category: str = Field(default="")  # Q1: Human-readable category
    domain_specialization: str = Field(default="")  # Q2: Frontend, Backend, etc.
    work_style_preference: str = Field(default="")  # Q3: Solo, Team, Leadership
    problem_solving_type: str = Field(default="")  # Q4: Building, Analyzing, Optimizing
    learning_style: str = Field(default="")  # Q5: Self-paced, Structured
    learning_speed: str = Field(default="moderate")  # Q6: Fast, Moderate, Slow
    career_urgency: str = Field(default="balanced")  # Q7: Immediate, Balanced, Long-term
    work_environment: str = Field(default="remote")  # Q8: Startup, Remote, Enterprise
    skill_level: str = Field(default="intermediate")  # Q13: Beginner, Intermediate, Advanced
    specialization_mode: str = Field(default="specialist")  # Q12: Specialist, Generalist, T-shaped
    social_impact: str = Field(default="neutral")  # Q11: High, Moderate, Neutral
    market_strategy: str = Field(default="balanced")  # Q14: Future-proof, Niche, Growth
    
    # Scoring fields
    technical_score: int = Field(default=60, ge=0, le=100)
    leadership_score: int = Field(default=60, ge=0, le=100)
    building_score: int = Field(default=60, ge=0, le=100)
    analyzing_score: int = Field(default=60, ge=0, le=100)
    optimizing_score: int = Field(default=60, ge=0, le=100)
    
    # New stream selection questionnaire fields (v1 - Class 10-12)
    class_level: str = Field(default="class-10")  # Class 10 or Class 12
    education_duration: str = Field(default="standard")  # Duration of education preferred
    recommended_stream: str = Field(default="")  # Science, Commerce, Arts
    stream_confidence: str = Field(default="medium")  # High, Medium, Low
    science_score: int = Field(default=0, ge=0, le=100)  # Science stream compatibility
    commerce_score: int = Field(default=0, ge=0, le=100)  # Commerce stream compatibility
    arts_score: int = Field(default=0, ge=0, le=100)  # Arts stream compatibility
    math_aptitude: str = Field(default="")  # Excellent, Good, Average, Struggling
    science_aptitude: str = Field(default="")  # Excellent, Good, Average, Struggling
    language_aptitude: str = Field(default="")  # Excellent, Good, Average, Struggling
    reasoning_ability: str = Field(default="")  # Excellent, Good, Average, Struggling
    career_vision: str = Field(default="")  # Career aspiration
    career_priority: str = Field(default="")  # What matters most
    overall_strength: str = Field(default="")  # Overall academic strength
    defense_interest: str = Field(default="")  # Army, Navy, Air Force, Police, Not interested
    work_environment: str = Field(default="")  # Outdoor/Field, Indoor/Office, Both
    family_income: str = Field(default="")       # e.g. "Below 2.5 LPA", "5-10 LPA", "Above 25 LPA"
    home_region: str = Field(default="")         # e.g. "North India", "South India", "Jammu & Kashmir"
    study_preference: str = Field(default="anywhere")  # "home_state", "nearby_states", "anywhere"


class College(BaseModel):
    name: str
    location: str
    stream: Literal["Science", "Commerce", "Arts"]
    courses: List[str]


class RecommendResponse(BaseModel):
    predicted_stream: str
    courses: List[str]
    career_paths: List[str]


# In-memory storage (simple demo storage)
quiz_submissions: Dict[str, Dict[str, str]] = {}
quiz_features: Dict[str, StudentData] = {}


college_data: List[College] = [
    College(
        name="Government College for Women Srinagar",
        location="Srinagar, J&K",
        stream="Science",
        courses=["B.Sc", "BCA", "B.Tech (Affiliated)"],
    ),
    College(
        name="SP College Srinagar",
        location="Srinagar, J&K",
        stream="Arts",
        courses=["B.A", "B.A (Political Science)", "B.A (English)"],
    ),
    College(
        name="GCET Jammu",
        location="Jammu, J&K",
        stream="Science",
        courses=["B.Tech CSE", "B.Tech Civil", "B.Tech Mechanical"],
    ),
    College(
        name="Government College Jammu",
        location="Jammu, J&K",
        stream="Commerce",
        courses=["B.Com", "BBA", "M.Com"],
    ),
]


def interest_to_number(interests: str) -> int:
    text = interests.lower()

    science_keywords = ["science", "engineering", "technology", "computer", "medical", "math"]
    commerce_keywords = ["commerce", "business", "accounting", "finance", "economics"]
    arts_keywords = ["arts", "design", "language", "history", "social", "writing"]

    science_score = sum(1 for word in science_keywords if word in text)
    commerce_score = sum(1 for word in commerce_keywords if word in text)
    arts_score = sum(1 for word in arts_keywords if word in text)

    if science_score >= commerce_score and science_score >= arts_score:
        return 0
    if commerce_score >= science_score and commerce_score >= arts_score:
        return 1
    return 2


def train_stream_model() -> RandomForestClassifier:
    """
    Train a simple Random Forest model.
    Features: [math_score, science_score, logical_reasoning, creativity, interests_encoded]
    Labels: Science, Commerce, Arts
    """
    X = [
        [92, 88, 90, 52, 0],
        [86, 91, 84, 57, 0],
        [78, 82, 80, 48, 0],
        [95, 94, 93, 45, 0],
        [75, 70, 68, 60, 0],
        [62, 58, 66, 64, 1],
        [70, 65, 74, 63, 1],
        [55, 60, 72, 58, 1],
        [68, 62, 76, 61, 1],
        [60, 54, 70, 69, 1],
        [50, 48, 55, 88, 2],
        [45, 52, 58, 91, 2],
        [57, 55, 60, 86, 2],
        [64, 61, 66, 84, 2],
        [72, 68, 69, 80, 2],
        [80, 78, 82, 62, 0],
        [66, 63, 73, 64, 1],
        [58, 56, 62, 85, 2],
    ]
    y = [
        "Science",
        "Science",
        "Science",
        "Science",
        "Science",
        "Commerce",
        "Commerce",
        "Commerce",
        "Commerce",
        "Commerce",
        "Arts",
        "Arts",
        "Arts",
        "Arts",
        "Arts",
        "Science",
        "Commerce",
        "Arts",
    ]

    model = RandomForestClassifier(n_estimators=120, random_state=42)
    model.fit(X, y)
    return model


stream_model = train_stream_model()


def features_from_answers(answers: Dict[str, str]) -> StudentData:
    """Convert text answers into numeric fields for demo model input."""
    text = " ".join(answers.values()).lower()

    science_keywords = ["math", "science", "computer", "technology", "engineering", "biology"]
    commerce_keywords = ["business", "account", "finance", "commerce", "economics"]
    arts_keywords = ["history", "language", "writing", "social", "arts", "design"]

    science_score = sum(1 for key in science_keywords if key in text)
    commerce_score = sum(1 for key in commerce_keywords if key in text)
    arts_score = sum(1 for key in arts_keywords if key in text)

    math_score = min(100, 45 + science_score * 8)
    science_subject_score = min(100, 45 + science_score * 8)
    logical_reasoning = min(100, 50 + max(science_score, commerce_score) * 7)
    creativity = min(100, 50 + arts_score * 8)

    if science_score >= commerce_score and science_score >= arts_score:
        interests = "science technology"
    elif commerce_score >= science_score and commerce_score >= arts_score:
        interests = "business finance"
    else:
        interests = "arts design"

    return StudentData(
        math_score=math_score,
        science_score=science_subject_score,
        logical_reasoning=logical_reasoning,
        creativity=creativity,
        interests=interests,
    )


def predict_stream(data: StudentData | Dict[str, object]) -> str:
    """
    Predict stream using Random Forest model.
    Required fields:
    - math score
    - science score
    - logical reasoning
    - creativity
    - interests
    """
    if isinstance(data, dict):
        student = StudentData(**data)
    else:
        student = data

    feature_vector = [
        student.math_score,
        student.science_score,
        student.logical_reasoning,
        student.creativity,
        interest_to_number(student.interests),
    ]

    predicted = stream_model.predict([feature_vector])[0]
    return str(predicted)


def stream_recommendations(stream: str, student_data: StudentData | None = None) -> RecommendResponse:
    """
    Generate personalized course and career recommendations based on stream and student profile.
    Uses enhanced careers database with 30+ career options.
    """
    if not student_data:
        # Fallback to generic recommendations if no student data
        if stream == "Science":
            return RecommendResponse(
                predicted_stream="Science",
                courses=["B.Tech CSE", "BCA", "B.Sc Computer Science", "MBBS"],
                career_paths=[
                    "Software Developer / Software Engineer",
                    "Data Scientist / Data Analyst",
                    "Artificial Intelligence / Machine Learning Engineer",
                    "Doctor / Medical Professional (MBBS)",
                ],
            )
        elif stream == "Commerce":
            return RecommendResponse(
                predicted_stream="Commerce",
                courses=["B.Com (Honors)", "BBA", "CA Foundation", "B.Sc Actuarial Science"],
                career_paths=[
                    "Chartered Accountant (CA)",
                    "Actuarial Science Professional",
                    "Investment Banker / Financial Analyst",
                    "Human Resources Manager / HR Professional",
                ],
            )
        else:
            return RecommendResponse(
                predicted_stream="Arts",
                courses=["B.A (English/History)", "BA Journalism", "BFA", "B.A Psychology"],
                career_paths=[
                    "Content Writer / Copywriter",
                    "Journalist / News Reporter",
                    "Teacher / Educator",
                    "Graphic Designer / UI-UX Designer",
                ],
            )

    # Get recommended careers from enhanced database based on student profile
    career_titles = [
        c["title"] for c in get_recommended_careers(
            stream=stream,
            specialization_interest=student_data.specialization_interest,
            risk_tolerance=student_data.risk_tolerance,
            key_strengths=student_data.key_strengths,
            people_interaction=student_data.people_interaction,
            career_drivers=student_data.career_drivers,
            defense_interest=student_data.defense_interest,
        )
    ]

    # Limit to top 4 career recommendations
    career_paths = career_titles[:4]

    # Generate course recommendations based on stream and career interests
    courses = []
    if stream == "Science":
        if any(x in str(career_paths).lower() for x in ["doctor", "medical", "biology"]):
            courses.extend(["MBBS", "B.Sc (Biology)", "BDS"])
        if any(x in str(career_paths).lower() for x in ["software", "developer", "data", "ai", "ml"]):
            courses.extend(["B.Tech CSE", "BCA", "B.Tech IT"])
        if any(x in str(career_paths).lower() for x in ["mechanical", "civil", "engineer"]):
            courses.extend(["B.Tech Mechanical", "B.Tech Civil"])
        if any(x in str(career_paths).lower() for x in ["cyber", "security"]):
            courses.extend(["B.Tech CSE (Cyber Security)", "BCA (Security)"])
        if not courses:
            courses = ["B.Tech CSE", "MBBS", "BCA", "B.Sc (Research)"]

    elif stream == "Commerce":
        if any(x in str(career_paths).lower() for x in ["chartered", "accountant", "ca"]):
            courses.extend(["B.Com (Honors)", "CA Foundation", "B.Com"])
        if any(x in str(career_paths).lower() for x in ["actuarial"]):
            courses.extend(["B.Sc Actuarial Science", "BA (Statistics)", "B.Com (Accounts)"])
        if any(x in str(career_paths).lower() for x in ["investment", "banker", "financial"]):
            courses.extend(["B.Com (Finance)", "BBA (Finance)", "MBA Finance"])
        if any(x in str(career_paths).lower() for x in ["hr", "human resource"]):
            courses.extend(["BBA (HR)", "B.Com", "PGDM HR"])
        if any(x in str(career_paths).lower() for x in ["marketing"]):
            courses.extend(["BBA (Marketing)", "B.Com", "Digital Marketing"])
        if not courses:
            courses = ["B.Com (Honors)", "BBA", "CA Foundation", "B.Sc Actuarial Science"]

    else:  # Arts
        if any(x in str(career_paths).lower() for x in ["journalist", "writer", "content"]):
            courses.extend(["BA Journalism", "BA (English)", "BA Media Studies"])
        if any(x in str(career_paths).lower() for x in ["designer", "graphic", "ui/ux"]):
            courses.extend(["BFA (Design)", "B.Design", "Diploma in Graphic Design"])
        if any(x in str(career_paths).lower() for x in ["teacher", "educator"]):
            courses.extend(["B.A (English/History)", "BEd", "BA (Subject)"])
        if any(x in str(career_paths).lower() for x in ["psychologist", "counselor"]):
            courses.extend(["BA Psychology", "M.Sc Psychology", "BA (Counseling)"])
        if any(x in str(career_paths).lower() for x in ["civil service", "ias", "ips"]):
            courses.extend(["B.A (Political Science)", "BA (History)", "Any BA Honors"])
        if not courses:
            courses = ["BA (English)", "BA Journalism", "BFA", "BA Psychology"]

    return RecommendResponse(
        predicted_stream=stream,
        courses=list(set(courses))[:4],
        career_paths=career_paths,
    )


def emerging_career_recommendations(student_data: StudentData | None = None) -> RecommendResponse:
    """
    Generate personalized recommendations based on emerging careers database.
    This is for the new questionnaire focused on high-demand, less-saturated careers.
    """
    if not student_data or not student_data.tech_interest:
        # Fallback to generic emerging careers
        emerging = get_top_emerging_careers()
        careers = [c["title"] for c in emerging[:4]]
        courses = [
            "Python Programming & Data Science",
            "Cloud Computing Fundamentals",
            "AI/ML Specialization",
            "Cybersecurity Essentials",
        ]
        return RecommendResponse(
            predicted_stream="Emerging Tech",
            courses=courses,
            career_paths=careers,
        )

    # Map tech interest to category for career filtering
    tech_int = student_data.tech_interest.lower()
    category_careers = {
        "AI_ML": ("AI & Machine Learning", [
            "LLM/Generative AI Engineer",
            "AI Safety Researcher",
            "Machine Learning Operations (MLOps) Engineer",
            "Computer Vision Specialist",
            "NLP (Natural Language Processing) Engineer",
        ]),
        "Cybersecurity_Cloud": ("Cybersecurity & Cloud", [
            "AI Security Architect",
            "Cloud Security Engineer",
            "Zero-Trust Security Specialist",
            "Quantum Computing Researcher",
            "DevOps Engineer",
        ]),
        "Data_Engineering": ("Data Engineering", [
            "Data Engineer",
            "Analytics Engineer",
            "Data Architect",
        ]),
        "Web3_Blockchain": ("Web3 & Blockchain", [
            "Smart Contract Developer",
            "Blockchain Architect",
            "Web3 Product Manager",
        ]),
        "Green_Sustainability": ("Green & Sustainability", [
            "Renewable Energy Engineer",
            "ESG (Environmental, Social, Governance) Analyst",
            "Sustainability Consultant",
            "Climate Tech Entrepreneur",
        ]),
        "HealthTech_Biotech": ("HealthTech & Biotech", [
            "Biomedical Data Scientist",
            "Health Tech Product Manager",
            "Medical Device Software Engineer",
        ]),
        "Content_Creator_Economy": ("Content & Creator Economy", [
            "AI Content Creator (Niche Expert)",
            "Digital Product Manager",
            "Growth Hacker / Product Marketer",
        ]),
        "Design_UX": ("Design & UX", [
            "AI/UX Researcher",
            "Interaction Designer / UI Specialist",
            "AR/VR Designer",
        ]),
        "Infrastructure_Platform": ("Infrastructure & Platform", [
            "Infrastructure Engineer",
            "Site Reliability Engineer (SRE)",
            "Database Engineer",
        ]),
    }
    
    # Find matching category
    selected_category = None
    selected_careers = []
    selected_stream = "Emerging Tech"
    
    for key, (stream_name, careers_list) in category_careers.items():
        if key.lower() in tech_int or key.replace("_", " ").lower() in tech_int:
            selected_category = stream_name
            selected_careers = careers_list
            selected_stream = f"Emerging Tech - {stream_name}"
            break
    
    # If no exact match found, try fuzzy matching
    if not selected_careers:
        if "ai" in tech_int and "ml" in tech_int:
            selected_category, selected_careers = category_careers["AI_ML"]
        elif "cyber" in tech_int or "cloud" in tech_int or "devops" in tech_int:
            selected_category, selected_careers = category_careers["Cybersecurity_Cloud"]
        elif "data" in tech_int:
            selected_category, selected_careers = category_careers["Data_Engineering"]
        elif "blockchain" in tech_int or "web3" in tech_int:
            selected_category, selected_careers = category_careers["Web3_Blockchain"]
        elif "green" in tech_int or "sustainability" in tech_int or "renewable" in tech_int:
            selected_category, selected_careers = category_careers["Green_Sustainability"]
        elif "health" in tech_int or "biotech" in tech_int or "medical" in tech_int:
            selected_category, selected_careers = category_careers["HealthTech_Biotech"]
        elif "content" in tech_int or "creator" in tech_int:
            selected_category, selected_careers = category_careers["Content_Creator_Economy"]
        elif "design" in tech_int or "ui" in tech_int or "ux" in tech_int or "ar" in tech_int or "vr" in tech_int:
            selected_category, selected_careers = category_careers["Design_UX"]
        elif "infrastructure" in tech_int or "sre" in tech_int or "kubernetes" in tech_int or "database" in tech_int:
            selected_category, selected_careers = category_careers["Infrastructure_Platform"]
        else:
            # Ultimate fallback
            selected_careers = list(category_careers["AI_ML"][1])
            selected_stream = "Emerging Tech - AI & Machine Learning"

    if selected_category:
        selected_stream = f"Emerging Tech - {selected_category}"

    # Generate recommended courses based on tech interest with strict matching
    courses = []
    
    if "ai" in tech_int and "ml" in tech_int:  # AI/ML interest
        courses = [
            "Python for Machine Learning",
            "Deep Learning & Neural Networks",
            "LLM & Generative AI",
            "AI/ML Specialization Bootcamp",
        ]
    elif "cyber" in tech_int or "zero-trust" in tech_int:  # Cybersecurity
        courses = [
            "Cybersecurity & Network Architecture",
            "Zero-Trust Security Specialization",
            "Incident Response & Threat Hunting",
            "Security Architecture Bootcamp",
        ]
    elif "cloud" in tech_int or "devops" in tech_int:  # Cloud/DevOps
        courses = [
            "Cloud Computing Fundamentals (AWS/Azure/GCP)",
            "DevOps & Infrastructure Automation",
            "Kubernetes & Container Orchestration",
            "Cloud Architecture Bootcamp",
        ]
    elif "data" in tech_int and "engineer" in tech_int:  # Data Engineering
        courses = [
            "SQL & Data Warehousing",
            "Big Data Engineering with Spark",
            "Real-time Data Pipelines",
            "Data Engineering Bootcamp",
        ]
    elif "blockchain" in tech_int or "web3" in tech_int or "smart" in tech_int:  # Blockchain/Web3
        courses = [
            "Blockchain Fundamentals",
            "Smart Contract Development (Solidity)",
            "Web3 & DeFi Specialization",
            "Crypto Architecture",
        ]
    elif "green" in tech_int or "sustainability" in tech_int or "renewable" in tech_int or "esg" in tech_int:  # Green Tech
        courses = [
            "Renewable Energy Engineering",
            "ESG & Sustainability Analytics",
            "Climate Tech Fundamentals",
            "Green Technology & Innovation",
        ]
    elif "health" in tech_int or "biotech" in tech_int or "medical" in tech_int or "biomedical" in tech_int:  # HealthTech
        courses = [
            "Biomedical Data Science",
            "HealthTech Solutions & Innovation",
            "Clinical Data Analysis",
            "Medical Device Engineering",
        ]
    elif "content" in tech_int or "creator" in tech_int or "growth" in tech_int:  # Content/Creator/Growth
        courses = [
            "Digital Marketing & Content Strategy",
            "Product Management Bootcamp",
            "Growth Hacking & Data Analytics",
            "Creator Economy Monetization",
        ]
    elif "design" in tech_int or "ui" in tech_int or "ux" in tech_int or "ar" in tech_int or "vr" in tech_int:  # Design/UX
        courses = [
            "UX/UI Design Fundamentals",
            "AR/VR Development & Design",
            "Product Design Bootcamp",
            "Interaction Design & Prototyping",
        ]
    elif "infrastructure" in tech_int or "sre" in tech_int or "kubernetes" in tech_int or "database" in tech_int:  # Infrastructure
        courses = [
            "Kubernetes & Container Orchestration",
            "Infrastructure as Code (Terraform)",
            "Site Reliability Engineering",
            "Distributed Systems & Database Design",
        ]
    else:
        # Fallback
        courses = [
            "Tech Skills Bootcamp",
            "Emerging Technologies Overview",
            "Full Stack Development",
            "Specialization Deep Dive",
        ]

    return RecommendResponse(
        predicted_stream=selected_stream,
        courses=courses[:4],
        career_paths=selected_careers[:4],
    )


def stream_selection_recommendations(student_data: StudentData) -> RecommendResponse:
    """
    Generate stream selection recommendations and degree options.
    Uses the enhanced_careers_database for richer, personalized results.
    """
    if not student_data.recommended_stream:
        stream = "Science"
    else:
        stream = student_data.recommended_stream

    # ---- Check if student wants defense/govt career ----
    defense_interest = student_data.defense_interest.lower() if student_data.defense_interest else ""
    wants_defense = any(kw in defense_interest for kw in [
        "army", "navy", "air force", "police", "nda", "crpf", "bsf", "cisf", "defense",
        "paramilitary", "very interested"
    ])

    # ---- Get personalized careers using enhanced database ----
    recommended_career_objects = get_recommended_careers(
        stream=stream,
        defense_interest=student_data.defense_interest,
        work_environment=student_data.work_environment,
        career_drivers=student_data.career_priority,
        key_strengths=student_data.career_vision,
    )
    career_paths = [c["title"] for c in recommended_career_objects[:6]]

    # ---- Degree recommendations per stream ----
    if stream == "Science":
        base_degrees = [
            "B.Tech Computer Science & Engineering (CSE)",
            "MBBS (Bachelor of Medicine, Bachelor of Surgery)",
            "B.Tech Electronics & Communication (ECE)",
            "B.Sc Physics / Chemistry / Mathematics",
            "B.Tech Mechanical / Civil Engineering",
        ]
        defense_degrees = [
            "NDA Entry (National Defence Academy) — after 12th PCM",
            "TES (Technical Entry Scheme — Army) — after 12th PCM",
            "AFCAT (Air Force Common Admission Test) — after Graduation",
            "SSC Tech Entry — Navy (B.Tech)",
        ]
        if not career_paths:
            career_paths = [
                "Software Developer / Engineer", "Doctor/Physician (MBBS)",
                "Indian Army Officer (NDA)", "Indian Air Force Officer (AFCAT)",
                "Civil Engineer", "Data Scientist"
            ]
    elif stream == "Commerce":
        base_degrees = [
            "B.Com (Bachelor of Commerce)",
            "BBA (Bachelor of Business Administration)",
            "CA Foundation & Intermediate — Chartered Accountancy",
            "B.Sc Economics / Statistics",
            "Integrated MBA (5 Year)",
        ]
        defense_degrees = [
            "UPSC CDS (Combined Defence Services) — Any Graduation",
            "SSC CPO (Sub-Inspector — Central Police) — Any Graduation",
            "UPSC CAPF (Asst Commandant CRPF/BSF/CISF) — Any Graduation",
        ]
        if not career_paths:
            career_paths = [
                "Chartered Accountant (CA)", "Civil Services Officer (IAS/IPS)",
                "Investment Banker", "Business Analyst",
                "State Police / IPS Officer", "HR Manager"
            ]
    else:  # Arts
        base_degrees = [
            "B.A. English Literature",
            "B.A. Psychology",
            "B.A. Political Science / History",
            "BA LLB (Law)",
            "B.Des (Bachelor of Design) / BFA",
        ]
        defense_degrees = [
            "UPSC CDS (Combined Defence Services) — Arts Graduation Route",
            "SSC CPO (Sub-Inspector of Police) — Any Graduation",
            "UPSC Civil Services (IAS / IPS / IFS) — Arts Background",
            "State PCS Examination — Police/Admin Services",
        ]
        if not career_paths:
            career_paths = [
                "Civil Services Officer (IAS/IPS/IFS)", "Lawyer/Advocate",
                "State Police / SI / Inspector", "Psychologist/Counselor",
                "Graphic Designer", "Content Writer"
            ]

    # Add defense degrees if interested
    if wants_defense:
        recommended_degrees = defense_degrees + base_degrees
    else:
        recommended_degrees = base_degrees

    return RecommendResponse(
        predicted_stream=f"{stream} Stream",
        courses=recommended_degrees[:5],
        career_paths=career_paths[:6],
    )


@app.get("/")
def root() -> Dict[str, str]:
    return {"message": "CareerPro FastAPI backend is running"}


@app.get("/health")
def health() -> Dict[str, str]:
    return {"status": "ok"}


@app.post("/quiz", response_model=QuizResponse)
def submit_quiz(payload: QuizRequest) -> QuizResponse:
    if not payload.answers:
        raise HTTPException(status_code=400, detail="answers cannot be empty")

    quiz_submissions[payload.user_id] = payload.answers

    if payload.data:
        quiz_features[payload.user_id] = payload.data
    else:
        quiz_features[payload.user_id] = features_from_answers(payload.answers)

    # Log quiz version for tracking
    if payload.data:
        if payload.data.recommended_stream:  # Stream selection v1
            quiz_version = "v1-stream-selection"
        elif payload.data.tech_interest:  # Emerging careers v2
            quiz_version = "v2-emerging"
        else:  # Default old version
            quiz_version = "v1-streams"
    else:
        quiz_version = "v1-streams"

    return QuizResponse(
        success=True,
        message=f"Quiz answers saved successfully ({quiz_version})",
        answer_count=len(payload.answers),
    )


@app.post("/recommend", response_model=RecommendResponse)
def get_recommendation(payload: RecommendRequest) -> RecommendResponse:
    # Priority 1: direct structured data
    if payload.data:
        student_data = payload.data
    # Priority 2: convert request answers to structured data
    elif payload.answers:
        student_data = features_from_answers(payload.answers)
    # Priority 3: fallback to saved quiz features
    elif payload.user_id in quiz_features:
        student_data = quiz_features[payload.user_id]
    # Priority 4: fallback to saved quiz answers
    elif payload.user_id in quiz_submissions:
        student_data = features_from_answers(quiz_submissions[payload.user_id])
    else:
        raise HTTPException(
            status_code=400,
            detail=(
                "No input found. Send data with math_score, science_score, logical_reasoning, "
                "creativity, interests or submit /quiz first."
            ),
        )

    # Detect which version of the quiz was used
    if student_data.recommended_stream:  # New stream selection questionnaire (v1)
        return stream_selection_recommendations(student_data)
    elif student_data.tech_interest:  # New emerging careers questionnaire (v2)
        return emerging_career_recommendations(student_data)
    else:  # Original stream-based questionnaire
        stream = predict_stream(student_data)
        return stream_recommendations(stream, student_data)


@app.get("/colleges", response_model=List[College])
def get_colleges(stream: str | None = None) -> List[College]:
    if not stream:
        return college_data

    stream_lower = stream.lower()
    return [college for college in college_data if college.stream.lower() == stream_lower]


@app.get("/colleges/recommended")
def get_recommended_colleges(
    stream: str,
    location_preference: str = "anywhere",
    family_income: str = "",
    home_region: str = "",
    study_preference: str = "anywhere",
    course: str = "",
) -> Dict:
    """
    Get colleges recommended based on stream, income, location, and specific course.
    Strips ' Stream' suffix automatically from stream names.
    When 'course' is given, filters colleges that offer that course.
    """
    clean_stream = stream.replace(" Stream", "").strip()

    colleges = get_colleges_for_recommendation(
        stream=clean_stream,
        location_preference=location_preference,
        family_income=family_income,
        home_region=home_region,
        study_preference=study_preference,
    )

    # Fallback: if income/location filter gives nothing, widen to stream-only
    if not colleges:
        colleges = get_colleges_for_recommendation(stream=clean_stream)

    # Course-specific filtering (keyword match against college's courses list)
    if course and course.strip():
        course_filtered = filter_colleges_by_course(colleges, course)
        # Only apply if we have meaningful results, otherwise keep stream results
        if course_filtered:
            colleges = course_filtered

    college_list = []
    for college in colleges[:60]:  # Up to 60 colleges per stream
        college_list.append({
            "id": college.get("id", ""),
            "name": college["name"],
            "location": college["location"],
            "region": college.get("region", ""),
            "state": college.get("state", ""),
            "stream": college["stream"],
            "specialties": college.get("specialties", []),
            "courses": college["courses"],
            "rating": college["rating"],
            "type": college["type"],
            "fee_range": college.get("fee_range", "medium"),
            "annual_fees": college.get("annual_fees", "Contact college"),
            "scholarship_available": college.get("scholarship_available", False),
        })

    return {
        "stream": clean_stream,
        "course": course,
        "location_preference": location_preference,
        "family_income": family_income,
        "home_region": home_region,
        "study_preference": study_preference,
        "colleges": college_list,
        "total": len(college_list),
    }


if __name__ == "__main__":
    uvicorn.run("fastapi_backend:app", host="0.0.0.0", port=8000, reload=True)
