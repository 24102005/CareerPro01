"""
Emerging & High-Demand Careers Database for CareerPro
Focuses on less-saturated, emerging, and high-growth career paths
Updated: 2026
"""

EMERGING_CAREERS = {
    "AI_ML_Specialists": {
        "careers": [
            {
                "title": "LLM/Generative AI Engineer",
                "demand": "Critical",
                "salary": "₹12-35 LPA",
                "growth": "45-60% YoY",
                "skills": ["Python", "Transformers", "Prompt Engineering", "Fine-tuning"],
                "saturation": "Very Low",
                "future_ready": "Extremely High",
                "upskilling_path": "3-6 months with ML background",
                "companies": "OpenAI, Google, Meta, Microsoft, Indian Startups",
                "specializations": ["Prompt Engineering", "Fine-tuning", "RAG Systems", "Multi-modal AI"],
            },
            {
                "title": "AI Safety Researcher",
                "demand": "Critical",
                "salary": "₹10-30 LPA",
                "growth": "40-50% YoY",
                "skills": ["AI Ethics", "Mathematics", "Research", "Policy"],
                "saturation": "Very Low",
                "future_ready": "Very High",
                "upskilling_path": "6-12 months",
                "companies": "DeepMind, Anthropic, OpenAI, Indian Research Institutions",
                "specializations": ["Alignment", "Robustness", "Interpretability"],
            },
            {
                "title": "Machine Learning Operations (MLOps) Engineer",
                "demand": "Very High",
                "salary": "₹10-25 LPA",
                "growth": "30-40% YoY",
                "skills": ["Python", "Docker", "Kubernetes", "CI/CD", "Data pipelines"],
                "saturation": "Low",
                "future_ready": "High",
                "upskilling_path": "6 months with DevOps background",
                "companies": "Tech companies, AWS, Google Cloud, startups",
                "specializations": ["Model deployment", "Data pipelines", "Monitoring"],
            },
            {
                "title": "Computer Vision Specialist",
                "demand": "Very High",
                "salary": "₹11-28 LPA",
                "growth": "25-35% YoY",
                "skills": ["Python", "OpenCV", "Deep Learning", "Image Processing"],
                "saturation": "Medium",
                "future_ready": "High",
                "upskilling_path": "6-9 months",
                "companies": "Self-driving companies, Robotics, Surveillance, Medical tech",
                "specializations": ["Object detection", "Facial recognition", "Medical imaging"],
            },
            {
                "title": "NLP (Natural Language Processing) Engineer",
                "demand": "Very High",
                "salary": "₹10-26 LPA",
                "growth": "28-40% YoY",
                "skills": ["Python", "NLTK", "Transformers", "Linguistics"],
                "saturation": "Low-Medium",
                "future_ready": "High",
                "upskilling_path": "6-8 months",
                "companies": "ChatGPT alternatives, Search engines, Content platforms",
                "specializations": ["Machine translation", "Sentiment analysis", "Question answering"],
            },
        ]
    },
    "Cybersecurity_Cloud": {
        "careers": [
            {
                "title": "AI Security Architect",
                "demand": "Critical",
                "salary": "₹15-40 LPA",
                "growth": "50-60% YoY",
                "skills": ["AI/ML", "Security", "Threat modeling", "Architecture"],
                "saturation": "Very Low",
                "future_ready": "Extremely High",
                "upskilling_path": "12-18 months",
                "companies": "Cybersecurity firms, Fortune 500s, Government agencies",
                "specializations": ["Adversarial ML", "Secure AI systems"],
            },
            {
                "title": "Cloud Security Engineer",
                "demand": "Very High",
                "salary": "₹12-28 LPA",
                "growth": "30-40% YoY",
                "skills": ["AWS/Azure/GCP", "Security compliance", "IAM", "Encryption"],
                "saturation": "Medium",
                "future_ready": "High",
                "upskilling_path": "6-12 months",
                "companies": "AWS, Azure, Google Cloud, Indian IT companies",
                "specializations": ["Container security", "Network security", "Data protection"],
            },
            {
                "title": "Zero-Trust Security Specialist",
                "demand": "Very High",
                "salary": "₹13-30 LPA",
                "growth": "35-45% YoY",
                "skills": ["Network security", "Identity management", "Risk assessment"],
                "saturation": "Very Low",
                "future_ready": "Very High",
                "upskilling_path": "9-12 months",
                "companies": "Enterprise security, Fintech, Healthcare tech",
                "specializations": ["Microsegmentation", "Access control"],
            },
            {
                "title": "Quantum Computing Researcher",
                "demand": "High",
                "salary": "₹15-35 LPA",
                "growth": "50% YoY",
                "skills": ["Quantum mechanics", "Python", "Qiskit/Cirq", "Linear algebra"],
                "saturation": "Very Low",
                "future_ready": "Extremely High",
                "upskilling_path": "12-24 months",
                "companies": "Google, IBM, IIT Bombay, Government labs",
                "specializations": ["Quantum algorithms", "Hardware design"],
            },
            {
                "title": "DevOps Engineer",
                "demand": "Very High",
                "salary": "₹11-24 LPA",
                "growth": "20-30% YoY",
                "skills": ["Docker", "Kubernetes", "CI/CD", "Infrastructure"],
                "saturation": "Medium-High",
                "future_ready": "High",
                "upskilling_path": "6-9 months",
                "companies": "Tech companies, Startups, Enterprise",
                "specializations": ["Container orchestration", "Automation"],
            },
        ]
    },
    "Data_Engineering": {
        "careers": [
            {
                "title": "Data Engineer",
                "demand": "Very High",
                "salary": "₹11-26 LPA",
                "growth": "25-35% YoY",
                "skills": ["Python/SQL", "Spark", "Data warehousing", "ETL"],
                "saturation": "Low-Medium",
                "future_ready": "High",
                "upskilling_path": "6-9 months",
                "companies": "Tech giants, Fintech, E-commerce, Analytics firms",
                "specializations": ["Big Data", "Real-time streaming", "Data lakes"],
            },
            {
                "title": "Analytics Engineer",
                "demand": "High",
                "salary": "₹10-23 LPA",
                "growth": "22-32% YoY",
                "skills": ["SQL", "dbt", "Analytics", "BI tools", "Data modeling"],
                "saturation": "Low",
                "future_ready": "High",
                "upskilling_path": "4-6 months",
                "companies": "BI tool companies, Analytics platforms, Tech startups",
                "specializations": ["Data modeling", "Metrics", "BI dashboards"],
            },
            {
                "title": "Data Architect",
                "demand": "High",
                "salary": "₹18-40 LPA",
                "growth": "20-30% YoY",
                "skills": ["Data warehousing", "Architecture", "Database design", "Leadership"],
                "saturation": "Very Low",
                "future_ready": "High",
                "upskilling_path": "18-24 months",
                "companies": "Enterprise organizations, Tech giants",
                "specializations": ["Cloud data platforms", "Data governance"],
            },
        ]
    },
    "Web3_Blockchain": {
        "careers": [
            {
                "title": "Smart Contract Developer",
                "demand": "Very High",
                "salary": "₹12-35 LPA",
                "growth": "40-50% YoY",
                "skills": ["Solidity", "Ethereum", "Web3.js", "Security audit"],
                "saturation": "Low",
                "future_ready": "Very High",
                "upskilling_path": "6-9 months",
                "companies": "DeFi protocols, Crypto exchanges, Blockchain startups",
                "specializations": ["DeFi", "NFTs", "Cross-chain bridges"],
            },
            {
                "title": "Blockchain Architect",
                "demand": "High",
                "salary": "₹15-40 LPA",
                "growth": "35-45% YoY",
                "skills": ["Blockchain design", "Cryptography", "System architecture"],
                "saturation": "Very Low",
                "future_ready": "Very High",
                "upskilling_path": "12-18 months",
                "companies": "Layer 1/2 projects, Enterprise blockchain",
                "specializations": ["Consensus mechanisms", "Scalability solutions"],
            },
            {
                "title": "Web3 Product Manager",
                "demand": "High",
                "salary": "₹12-30 LPA",
                "growth": "30-40% YoY",
                "skills": ["Product strategy", "Blockchain knowledge", "Community building"],
                "saturation": "Very Low",
                "future_ready": "Very High",
                "upskilling_path": "6-12 months",
                "companies": "Crypto startups, Web3 platforms, DAO organizations",
                "specializations": ["Token economics", "Community"],
            },
        ]
    },
    "Green_Sustainability": {
        "careers": [
            {
                "title": "Renewable Energy Engineer",
                "demand": "Very High",
                "salary": "₹10-24 LPA",
                "growth": "25-35% YoY",
                "skills": ["Solar/Wind technology", "Power systems", "Electronics", "Project management"],
                "saturation": "Low",
                "future_ready": "Very High",
                "upskilling_path": "12-18 months",
                "companies": "MNRE, Adani Green, ReNew Power, Tata Solar",
                "specializations": ["Solar PV", "Wind energy", "Energy storage"],
            },
            {
                "title": "ESG (Environmental, Social, Governance) Analyst",
                "demand": "Very High",
                "salary": "₹10-25 LPA",
                "growth": "28-38% YoY",
                "skills": ["Sustainability reporting", "Data analysis", "Policy knowledge"],
                "saturation": "Low",
                "future_ready": "High",
                "upskilling_path": "6-9 months",
                "companies": "Rating agencies, Investment funds, Corporate ESG teams",
                "specializations": ["Carbon accounting", "Impact measurement"],
            },
            {
                "title": "Sustainability Consultant",
                "demand": "High",
                "salary": "₹12-28 LPA",
                "growth": "25-35% YoY",
                "skills": ["Consulting", "Sustainability strategy", "Project management"],
                "saturation": "Low-Medium",
                "future_ready": "High",
                "upskilling_path": "9-12 months",
                "companies": "McKinsey, Boston Consulting Group, Sustainability firms",
                "specializations": ["Carbon reduction", "Circular economy"],
            },
            {
                "title": "Climate Tech Entrepreneur",
                "demand": "Very High",
                "salary": "₹Varies (High potential)",
                "growth": "50-100% YoY",
                "skills": ["Tech innovation", "Climate knowledge", "Business"],
                "saturation": "Very Low",
                "future_ready": "Extremely High",
                "upskilling_path": "6-12 months",
                "companies": "Startup ecosystem, VC-backed climate tech",
                "specializations": ["Carbon capture", "AgriTech", "CleanTech"],
            },
        ]
    },
    "HealthTech_Biotech": {
        "careers": [
            {
                "title": "Biomedical Data Scientist",
                "demand": "Very High",
                "salary": "₹11-28 LPA",
                "growth": "30-40% YoY",
                "skills": ["Python", "Bioinformatics", "Statistics", "Medical knowledge"],
                "saturation": "Very Low",
                "future_ready": "Very High",
                "upskilling_path": "9-12 months",
                "companies": "Biotech firms, Pharma companies, Hospital chains",
                "specializations": ["Genomics", "Drug discovery", "Clinical trials"],
            },
            {
                "title": "Health Tech Product Manager",
                "demand": "High",
                "salary": "₹11-26 LPA",
                "growth": "25-35% YoY",
                "skills": ["Product strategy", "Healthcare knowledge", "Regulatory compliance"],
                "saturation": "Low",
                "future_ready": "High",
                "upskilling_path": "6-12 months",
                "companies": "HealthTech startups, Telemedicine platforms, Hospital software",
                "specializations": ["Telemedicine", "Diagnostics", "Mental health tech"],
            },
            {
                "title": "Medical Device Software Engineer",
                "demand": "High",
                "salary": "₹12-27 LPA",
                "growth": "20-30% YoY",
                "skills": ["Embedded systems", "Regulatory compliance (FDA/CE)", "Medical devices"],
                "saturation": "Very Low",
                "future_ready": "High",
                "upskilling_path": "12-18 months",
                "companies": "GE Healthcare, Philips, Indian medical device firms",
                "specializations": ["IoT medical devices", "AI diagnostics"],
            },
        ]
    },
    "Content_Creator_Economy": {
        "careers": [
            {
                "title": "AI Content Creator (Niche Expert)",
                "demand": "High",
                "salary": "₹5-50 LPA (Variable)",
                "growth": "40-100% YoY",
                "skills": ["Content creation", "AI tools", "Niche expertise", "Marketing"],
                "saturation": "Medium",
                "future_ready": "High",
                "upskilling_path": "3-6 months",
                "companies": "YouTube, Substack, Patreon, Creatorly, Self-employed",
                "specializations": ["YouTube", "TikTok", "Newsletters", "Podcasts"],
            },
            {
                "title": "Digital Product Manager",
                "demand": "High",
                "salary": "₹10-28 LPA",
                "growth": "22-32% YoY",
                "skills": ["Product strategy", "Data analysis", "User psychology"],
                "saturation": "Medium",
                "future_ready": "High",
                "upskilling_path": "6-12 months",
                "companies": "EdTech, SaaS, Fintech, ProductHunt companies",
                "specializations": ["No-code products", "Community products"],
            },
            {
                "title": "Growth Hacker / Product Marketer",
                "demand": "Very High",
                "salary": "₹9-24 LPA",
                "growth": "20-28% YoY",
                "skills": ["Data analysis", "Marketing", "Experimentation", "Copywriting"],
                "saturation": "Medium-High",
                "future_ready": "Medium",
                "upskilling_path": "4-6 months",
                "companies": "Tech startups, SaaS companies, Growth agencies",
                "specializations": ["Viral loops", "Retention", "Conversion optimization"],
            },
        ]
    },
    "Design_UX": {
        "careers": [
            {
                "title": "AI/UX Researcher",
                "demand": "High",
                "salary": "₹11-26 LPA",
                "growth": "25-35% YoY",
                "skills": ["User research", "AI knowledge", "Data analysis", "Qualitative research"],
                "saturation": "Very Low",
                "future_ready": "Very High",
                "upskilling_path": "6-12 months",
                "companies": "FAANG, Design studios, HealthTech, EdTech",
                "specializations": ["Usability testing", "Voice UI", "AR/VR UX"],
            },
            {
                "title": "Interaction Designer / UI Specialist",
                "demand": "High",
                "salary": "₹9-22 LPA",
                "growth": "18-25% YoY",
                "skills": ["Figma/Adobe XD", "Interaction design", "Prototyping"],
                "saturation": "Medium",
                "future_ready": "Medium",
                "upskilling_path": "4-6 months",
                "companies": "Design agencies, Tech companies, Startups",
                "specializations": ["Motion design", "Voice interfaces", "3D design"],
            },
            {
                "title": "AR/VR Designer",
                "demand": "High",
                "salary": "₹11-25 LPA",
                "growth": "30-40% YoY",
                "skills": ["3D design", "AR/VR tools", "Unity/Unreal", "Spatial design"],
                "saturation": "Very Low",
                "future_ready": "Very High",
                "upskilling_path": "9-12 months",
                "companies": "AR/VR startups, Game studios, Enterprise AR",
                "specializations": ["Metaverse design", "Industrial AR", "Gaming"],
            },
        ]
    },
    "Infrastructure_Platform": {
        "careers": [
            {
                "title": "Infrastructure Engineer",
                "demand": "Very High",
                "salary": "₹12-28 LPA",
                "growth": "22-30% YoY",
                "skills": ["Terraform", "Kubernetes", "Cloud platforms", "System design"],
                "saturation": "Medium",
                "future_ready": "High",
                "upskilling_path": "6-12 months",
                "companies": "Cloud providers, Tech companies, Startups",
                "specializations": ["Serverless", "Edge computing", "Multi-cloud"],
            },
            {
                "title": "Site Reliability Engineer (SRE)",
                "demand": "Very High",
                "salary": "₹13-30 LPA",
                "growth": "25-35% YoY",
                "skills": ["Systems design", "Reliability", "Incident management", "Automation"],
                "saturation": "Low-Medium",
                "future_ready": "High",
                "upskilling_path": "12-18 months",
                "companies": "Tech giants, Fintech, High-scale startups",
                "specializations": ["Observability", "Cost optimization", "Chaos engineering"],
            },
            {
                "title": "Database Engineer",
                "demand": "High",
                "salary": "₹13-32 LPA",
                "growth": "20-28% YoY",
                "skills": ["SQL/NoSQL", "Database design", "Performance tuning", "Distributed systems"],
                "saturation": "Low",
                "future_ready": "High",
                "upskilling_path": "9-12 months",
                "companies": "Database companies, Tech companies, Enterprise",
                "specializations": ["TimeSeries DBs", "Graph DBs", "Vector DBs"],
            },
        ]
    },
}


def get_emerging_careers_by_interest(interest: str) -> list:
    """Get careers by technology interest"""
    interest_lower = interest.lower()
    results = []
    
    for category, data in EMERGING_CAREERS.items():
        for career in data["careers"]:
            results.append(career)
    
    return results


def get_top_emerging_careers(
    skill_level: str = "intermediate",
    learning_style: str = "self-paced",
    urgency: str = "flexible",
    people_interaction: str = "moderate",
) -> list:
    """
    Get top emerging careers based on learner profile
    
    Args:
        skill_level: "beginner", "intermediate", "advanced"
        learning_style: "self-paced", "structured", "hands-on"
        urgency: "immediate-income", "balanced", "long-term-growth"
        people_interaction: "solo", "moderate", "high"
    """
    all_careers = []
    
    for category, data in EMERGING_CAREERS.items():
        all_careers.extend(data["careers"])
    
    # Filter and score based on profile
    scored_careers = []
    for career in all_careers:
        score = 0
        
        # Urgency scoring
        if urgency == "immediate-income":
            if float(career["salary"].split("-")[0].replace("₹", "").replace(" LPA", "")) > 10:
                score += 20
        elif urgency == "long-term-growth":
            if ">30%" in career["growth"]:
                score += 25
        else:  # balanced
            score += 15
        
        # Skill level scoring
        if skill_level == "beginner":
            if "3-6 months" in career["upskilling_path"]:
                score += 20
        elif skill_level == "advanced":
            score += 10  # Most emerging careers suit advanced
        else:  # intermediate
            score += 15
        
        # Saturation (prefer lower saturation)
        saturation_value = {
            "Very Low": 25,
            "Low": 20,
            "Low-Medium": 15,
            "Medium": 10,
            "Medium-High": 5,
        }
        score += saturation_value.get(career["saturation"], 5)
        
        # Future-readiness
        future_value = {
            "Extremely High": 20,
            "Very High": 18,
            "High": 15,
            "Medium": 10,
        }
        score += future_value.get(career["future_ready"], 5)
        
        scored_careers.append((career, score))
    
    # Sort by score descending
    scored_careers.sort(key=lambda x: x[1], reverse=True)
    
    return [career for career, score in scored_careers[:10]]


def search_career_emerging(title: str) -> dict | None:
    """Search for specific emerging career"""
    title_lower = title.lower()
    
    for category, data in EMERGING_CAREERS.items():
        for career in data["careers"]:
            if title_lower in career["title"].lower():
                return {**career, "category": category}
    
    return None


def get_career_upskilling_plan(career_title: str) -> dict:
    """Get upskilling plan for a specific emerging career"""
    career = search_career_emerging(career_title)
    
    if not career:
        return {}
    
    return {
        "career": career["title"],
        "timeline": career["upskilling_path"],
        "key_skills": career["skills"],
        "current_saturation": career["saturation"],
        "growth_potential": career["growth"],
        "difficulty": "Medium" if "9-12 months" in career["upskilling_path"] else "Easy" if "3-6 months" in career["upskilling_path"] else "Hard",
    }


if __name__ == "__main__":
    # Test functions
    print("Top 5 Emerging Careers for Beginners:")
    careers = get_top_emerging_careers(skill_level="beginner", urgency="balanced")
    for i, career in enumerate(careers[:5], 1):
        print(f"{i}. {career['title']} - {career['demand']} Demand - {career['salary']}")
    
    print("\nSearching for AI Engineering roles:")
    result = search_career_emerging("LLM")
    if result:
        print(f"Found: {result['title']}")
        print(f"  Salary: {result['salary']}")
        print(f"  Growth: {result['growth']}")
