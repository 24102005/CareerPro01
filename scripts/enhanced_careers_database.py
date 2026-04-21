"""
Enhanced Careers Database for CareerPro
Contains 70+ career options including rare, niche, and high-demand paths
across Science, Commerce, Arts, and Defense streams.
"""

CAREERS_DATABASE = {
    "Science": {
        "core": [
            # -- Core Tech --
            {"title": "Software Developer / Software Engineer", "salary_range": "₹4-15 LPA", "demand": "Very High", "skills": ["Programming", "Problem Solving", "System Design"], "education": "B.Tech CSE, B.Tech IT, BCA", "growth": "15-20% annual growth", "specializations": ["Web Development", "Mobile App", "AI/ML", "Cloud Computing"], "job_stability": "High"},
            {"title": "Data Scientist / Data Analyst", "salary_range": "₹5-18 LPA", "demand": "Very High", "skills": ["Python/R", "Machine Learning", "Statistics", "Data Visualization"], "education": "B.Tech CSE, B.Sc Statistics, MBA (Analytics)", "growth": "20-25% annual growth", "specializations": ["Big Data", "AI/ML", "Business Analytics", "Finance Analytics"], "job_stability": "High"},
            {"title": "Artificial Intelligence / Machine Learning Engineer", "salary_range": "₹6-20 LPA", "demand": "Very High", "skills": ["Deep Learning", "TensorFlow", "Python", "Mathematics"], "education": "B.Tech CSE, M.Tech AI/ML", "growth": "25-30% annual growth", "specializations": ["NLP", "Computer Vision", "Robotics", "Autonomous Systems"], "job_stability": "Very High"},
            {"title": "Cybersecurity Expert / Ethical Hacker", "salary_range": "₹5-16 LPA", "demand": "Very High", "skills": ["Network Security", "Ethical Hacking", "Risk Management", "Penetration Testing"], "education": "B.Tech CSE, CEH, CISSP Certification, EC-Council", "growth": "18-22% annual growth — critical shortage", "specializations": ["Cloud Security", "Application Security", "Forensic Analysis", "Bug Bounty"], "job_stability": "Very High"},
            # -- Medical / Bio --
            {"title": "Doctor / Medical Professional (MBBS)", "salary_range": "₹5-25 LPA", "demand": "High", "skills": ["Clinical Knowledge", "Patient Care", "Decision Making"], "education": "MBBS, MD, Specializations (MS, DM)", "growth": "8-10% annual growth", "specializations": ["Cardiology", "Surgery", "Pediatrics", "Psychiatry", "Dermatology"], "job_stability": "Very High"},
            {"title": "Genetic Counselor / Bioinformatics Scientist", "salary_range": "₹4-18 LPA", "demand": "High — only ~300 counselors in all of India", "skills": ["Genetics", "Molecular Biology", "Bioinformatics Tools", "Patient Counseling"], "education": "B.Sc Genetics/Biotechnology + M.Sc Bioinformatics or Genetic Counseling", "growth": "25-30% — personalized medicine era has begun", "specializations": ["Prenatal Counseling", "Cancer Genomics", "Rare Disease Diagnosis", "CRISPR Research"], "job_stability": "High"},
            # -- Engineering --
            {"title": "Civil Engineer", "salary_range": "₹3-12 LPA", "demand": "High", "skills": ["Design", "Project Management", "CAD", "Technical Knowledge"], "education": "B.Tech Civil Engineering", "growth": "8-12% annual growth", "specializations": ["Construction", "Infrastructure", "Water Management", "Urban Planning"], "job_stability": "High"},
            {"title": "Mechanical Engineer", "salary_range": "₹3-12 LPA", "demand": "High", "skills": ["Design", "Manufacturing", "Thermodynamics", "CAD"], "education": "B.Tech Mechanical Engineering", "growth": "8-12% annual growth", "specializations": ["Automotive", "Aerospace", "Energy", "Manufacturing"], "job_stability": "High"},
            {"title": "Robotics / Automation Engineer", "salary_range": "₹6-22 LPA", "demand": "Very High — Industry 4.0 revolution", "skills": ["Mechanical Design", "Electronics", "Python/C++", "Control Systems", "AI"], "education": "B.Tech Mechatronics / Robotics / CSE + robotics specialization", "growth": "20-25% — automation replacing manual work worldwide", "specializations": ["Industrial Robots", "Surgical Robots", "Autonomous Vehicles", "Drone Technology"], "job_stability": "Very High"},
            {"title": "Marine Engineer / Naval Architect", "salary_range": "₹5-25 LPA + Sea Allowances", "demand": "Medium-High (Globally Critical)", "skills": ["Mechanical Systems", "Ship Design", "Ocean Engineering", "Thermodynamics"], "education": "B.Tech Marine Engineering (CUSAT, Tolani, etc.) + MMD Certification", "growth": "12-18% — shortage of qualified marine engineers worldwide", "specializations": ["Ship Design", "Offshore Platforms", "Marine Power Systems", "Port Engineering"], "job_stability": "Very High"},
            # -- Rare & Niche --
            {"title": "Quantum Computing Researcher / Engineer", "salary_range": "₹10-40 LPA (global demand)", "demand": "Emerging — one of world's rarest and most valued fields", "skills": ["Quantum Mechanics", "Linear Algebra", "Python (Qiskit)", "Physics"], "education": "B.Tech/B.Sc Physics or CSE + M.Sc/PhD Quantum Computing", "growth": "40-60% projected — Google, IBM, ISRO all hiring", "specializations": ["Quantum Algorithms", "Quantum Cryptography", "Quantum ML", "Photonic Computing"], "job_stability": "Very High"},
            {"title": "Blockchain Developer / Web3 Engineer", "salary_range": "₹8-30 LPA (massively underpopulated)", "demand": "Very High — less than 0.1% of developers are blockchain experts", "skills": ["Solidity", "Smart Contracts", "Ethereum", "Python", "Cryptography"], "education": "B.Tech CSE + Blockchain certifications", "growth": "300%+ demand growth — critical shortage of qualified talent", "specializations": ["DeFi Protocols", "NFT Platforms", "Supply Chain Blockchain", "CBDC"], "job_stability": "High"},
            {"title": "Commercial Pilot (Aviation)", "salary_range": "₹15-80 LPA (Captain)", "demand": "High — India needs 9,000+ pilots by 2030", "skills": ["Navigation", "Situational Awareness", "Communication", "Decision Making"], "education": "12th PCM + CPL (Commercial Pilot License) from DGCA approved flying school", "growth": "India aviation growing 15-20% annually; global pilot shortage", "specializations": ["Commercial Airlines", "Cargo Aviation", "Helicopter Pilot", "Flight Instructor"], "job_stability": "High"},
            {"title": "Forensic Scientist / Crime Analyst", "salary_range": "₹3-12 LPA (Govt) / ₹5-20 LPA (Private)", "demand": "High — growing with law enforcement needs", "skills": ["Chemistry", "Biology", "Evidence Analysis", "Report Writing"], "education": "B.Sc Forensic Science, M.Sc Forensic Science", "growth": "15-20% — expanded digital forensics sector", "specializations": ["DNA Analysis", "Toxicology", "Digital Forensics", "Ballistics"], "job_stability": "High"},
            {"title": "Space Technology / Aerospace Scientist (ISRO)", "salary_range": "₹7-25 LPA", "demand": "Medium-High — NewSpace economy growing 10x", "skills": ["Aerospace Engineering", "Orbital Mechanics", "Propulsion", "Mathematics"], "education": "B.Tech Aerospace / Mechanical + M.Tech / ICRB exam for ISRO", "growth": "India's space market to reach $16B by 2025", "specializations": ["Satellite Technology", "Launch Vehicles", "Remote Sensing", "Space Medicine"], "job_stability": "Very High"},
            {"title": "Research Scientist / Researcher", "salary_range": "₹3-15 LPA", "demand": "Medium-High", "skills": ["Research", "Analysis", "Writing", "Technical Knowledge"], "education": "M.Tech, PhD, B.Sc Honours", "growth": "10-15% annual growth", "specializations": ["Physics", "Chemistry", "Biology", "Nanotechnology"], "job_stability": "Medium"},
            # -- Defense (Science route) --
            {"title": "Indian Army Officer (NDA / TES / CDSE)", "salary_range": "₹6-18 LPA + Allowances", "demand": "High", "skills": ["Leadership", "Physical Fitness", "Discipline", "Decision Making", "Teamwork"], "education": "NDA after 12th Science, B.Tech + TES, CDSE after Graduation", "growth": "Structured promotions (Lt → Capt → Major → Col → Brigadier)", "specializations": ["Infantry", "Artillery", "Corps of Engineers", "Signals", "Army Medical Corps"], "job_stability": "Very High"},
            {"title": "Indian Navy Officer (NDA / SSC)", "salary_range": "₹6-18 LPA + Allowances", "demand": "Medium-High", "skills": ["Navigation", "Engineering", "Leadership", "Physical Fitness"], "education": "NDA after 12th PCM, SSC Tech for B.Tech graduates", "growth": "Rank-based promotions with pension benefits", "specializations": ["Executive Branch", "Engineering Branch", "Submarine Arm"], "job_stability": "Very High"},
            {"title": "Indian Air Force Officer (NDA / AFCAT)", "salary_range": "₹6-20 LPA + Allowances", "demand": "Medium-High", "skills": ["Technical Aptitude", "Quick Reflexes", "Discipline", "Aeronautics"], "education": "NDA after 12th PCM, AFCAT after Graduation", "growth": "Flying Officer → Flt Lt → Sqn Ldr → Wing Cdr", "specializations": ["Flying Branch", "Technical Branch", "Ground Duty Branch"], "job_stability": "Very High"},
            {"title": "ISRO / DRDO Scientist", "salary_range": "₹7-20 LPA", "demand": "Medium", "skills": ["Aerospace Engineering", "Electronics", "Research", "Advanced Mathematics"], "education": "B.Tech/M.Tech (Electronics, Aerospace, CS, Mechanical) + ICRB Exam", "growth": "Scientist B → C → D → E → F rank progression", "specializations": ["Rocket Propulsion", "Satellites", "Missile Technology", "Defense R&D"], "job_stability": "Very High"},
        ],
        "recommended": [
            "Software Developer / Software Engineer",
            "Data Scientist / Data Analyst",
            "Artificial Intelligence / Machine Learning Engineer",
            "Cybersecurity Expert / Ethical Hacker",
            "Quantum Computing Researcher / Engineer",
            "Blockchain Developer / Web3 Engineer",
            "Robotics / Automation Engineer",
            "Commercial Pilot (Aviation)",
            "Marine Engineer / Naval Architect",
            "Forensic Scientist / Crime Analyst",
            "Space Technology / Aerospace Scientist (ISRO)",
            "Genetic Counselor / Bioinformatics Scientist",
            "Doctor / Medical Professional (MBBS)",
            "Indian Army Officer (NDA / TES / CDSE)",
            "Indian Air Force Officer (NDA / AFCAT)",
            "ISRO / DRDO Scientist",
        ],
    },

    "Commerce": {
        "core": [
            # -- Core Finance --
            {"title": "Chartered Accountant (CA)", "salary_range": "₹4-25 LPA", "demand": "Very High", "skills": ["Financial Analysis", "Taxation", "Auditing", "Compliance"], "education": "CA (ICAI), B.Com, Articleship training", "growth": "10-15% annual growth", "specializations": ["Taxation", "Auditing", "Forensic Accounting", "Corporate Finance"], "job_stability": "Very High"},
            {"title": "Actuarial Scientist", "salary_range": "₹8-50 LPA — one of India's highest-paid professions", "demand": "Very High — Only ~450 Fellows in India vs thousands needed", "skills": ["Advanced Mathematics", "Statistics", "Risk Modeling", "Financial Theory"], "education": "B.Sc Statistics/Mathematics + IAI Actuarial Exams (CT1-CT9) or IFOA (UK)", "growth": "25-30% — massive supply shortage; actuaries are rarest professionals in India", "specializations": ["Life Insurance", "General Insurance", "Pension Actuary", "Enterprise Risk", "Re-Insurance"], "job_stability": "Very High"},
            {"title": "Quantitative Analyst (Quant Finance)", "salary_range": "₹10-60 LPA (Wall Street firms pay ₹2-5 Cr+)", "demand": "Very High — Extremely rare combination of math + finance + coding", "skills": ["Stochastic Calculus", "Python/R", "Derivatives Pricing", "Linear Algebra", "Statistics"], "education": "B.Sc/B.Tech (Maths/Physics/CS) + M.Sc Financial Mathematics or MBA Finance (IIM)", "growth": "One of the highest-paying careers in financial services globally", "specializations": ["Derivatives Trading", "Risk Management", "Algorithmic Trading", "High-Frequency Trading"], "job_stability": "High"},
            {"title": "Investment Banker / Financial Analyst", "salary_range": "₹6-30 LPA", "demand": "High", "skills": ["Financial Modeling", "Valuation", "M&A", "Market Analysis"], "education": "B.Com, MBA Finance, CFA", "growth": "12-18% annual growth", "specializations": ["M&A", "Equity Research", "Fixed Income", "Corporate Finance"], "job_stability": "High"},
            {"title": "ESG Analyst / Sustainability Consultant", "salary_range": "₹5-20 LPA", "demand": "Emerging — Very High demand due to global ESG regulations", "skills": ["Environmental Science", "Financial Reporting", "Stakeholder Management", "Data Analysis"], "education": "MBA Sustainability / Environment Studies + CFA-ESG certification", "growth": "30-40% — SEBI BRSR regulations driving demand in India", "specializations": ["Climate Finance", "Green Bonds", "Carbon Credits", "Sustainable Supply Chain"], "job_stability": "High"},
            {"title": "Forensic Accountant / Fraud Examiner", "salary_range": "₹5-20 LPA", "demand": "High — Corporate fraud cases growing 300% in India", "skills": ["Accounting", "Investigation", "Legal Procedure", "Data Analytics"], "education": "CA/B.Com + CFE (Certified Fraud Examiner) Certification", "growth": "20-25% — CBI, ED, and Big4 all hiring aggressively", "specializations": ["Litigation Support", "Insurance Fraud", "Financial Crimes", "Anti-Money Laundering"], "job_stability": "Very High"},
            # -- Management/HR --
            {"title": "Human Resources Manager / HR Professional", "salary_range": "₹3-12 LPA", "demand": "High", "skills": ["People Management", "Communication", "Problem Solving", "Negotiation"], "education": "B.Com, BBA, PGDM HR", "growth": "10-15% annual growth", "specializations": ["Recruitment", "HR Strategy", "Compensation", "Employee Relations"], "job_stability": "High"},
            {"title": "Management Consultant", "salary_range": "₹5-20 LPA", "demand": "High", "skills": ["Strategic Thinking", "Analysis", "Communication", "Project Management"], "education": "B.Com, MBA, PGDM", "growth": "10-15% annual growth", "specializations": ["Operations", "Strategy", "Digital Transformation", "Organizational Change"], "job_stability": "High"},
            {"title": "Marketing Manager / Digital Marketer", "salary_range": "₹3-12 LPA", "demand": "High", "skills": ["Digital Strategy", "Analytics", "Communication", "Creative Thinking"], "education": "B.Com, MBA Marketing, Digital Marketing Certifications", "growth": "12-15% annual growth", "specializations": ["Digital Marketing", "Brand Management", "Product Marketing", "Social Media"], "job_stability": "High"},
            {"title": "Business Analyst", "salary_range": "₹3-10 LPA", "demand": "High", "skills": ["Data Analysis", "Problem Solving", "Communication", "Business Acumen"], "education": "B.Com, BBA, Business Analytics Certifications", "growth": "10-15% annual growth", "specializations": ["Financial Analysis", "Process Improvement", "Data Analytics"], "job_stability": "High"},
            {"title": "Entrepreneur / Business Owner", "salary_range": "₹Variable (unlimited)", "demand": "High", "skills": ["Leadership", "Innovation", "Risk Taking", "Business Acumen"], "education": "B.Com, MBA", "growth": "Variable", "specializations": ["Startup", "E-commerce", "Service Business", "Manufacturing"], "job_stability": "Low-Medium"},
            {"title": "Financial Planner / Wealth Manager", "salary_range": "₹4-15 LPA", "demand": "High", "skills": ["Financial Analysis", "Client Management", "Market Knowledge"], "education": "B.Com, CFP, SEBI Certifications", "growth": "8-12% annual growth", "specializations": ["Retirement Planning", "Investment Planning", "Tax Planning"], "job_stability": "High"},
            {"title": "Banking Officer / Bank Manager (IBPS/SBI)", "salary_range": "₹3-10 LPA", "demand": "High", "skills": ["Financial Knowledge", "Customer Service", "Decision Making"], "education": "B.Com + IBPS PO/Clerk/SBI PO Exam", "growth": "5-8% annual growth", "specializations": ["Retail Banking", "Corporate Banking", "Government Banking"], "job_stability": "Very High"},
            # -- Defense/Govt (Commerce route) --
            {"title": "Civil Services Officer (IAS / IPS / IFS) via UPSC", "salary_range": "₹6-25 LPA + Perks", "demand": "High", "skills": ["Leadership", "Decision Making", "Public Administration", "Ethics", "GK"], "education": "Any Graduation + UPSC CSE Exam", "growth": "IAS → SDM → DM → DC → Chief Secretary", "specializations": ["IAS (Administration)", "IPS (Police)", "IFS (Foreign Services)", "IRS (Revenue)"], "job_stability": "Very High"},
            {"title": "Indian Army Officer (CDS - Commerce Graduate Route)", "salary_range": "₹6-18 LPA + Allowances", "demand": "Medium-High", "skills": ["Leadership", "Physical Fitness", "Discipline", "Management"], "education": "Any Graduation + UPSC CDS Exam", "growth": "Lt → Capt → Major → Col → Brigadier → General", "specializations": ["Army Service Corps", "Army Ordnance Corps", "Army Education Corps"], "job_stability": "Very High"},
            {"title": "State Police / IPS Officer", "salary_range": "₹5-18 LPA + Allowances", "demand": "High", "skills": ["Leadership", "Law Enforcement", "Communication", "Physical Fitness"], "education": "Any Graduation + State PSC Exam or UPSC CSE for IPS", "growth": "SI → Inspector → DSP → SP → DIG → IG", "specializations": ["Traffic Police", "CID", "Crime Branch", "Anti-Terrorism"], "job_stability": "Very High"},
        ],
        "recommended": [
            "Actuarial Scientist",
            "Quantitative Analyst (Quant Finance)",
            "Chartered Accountant (CA)",
            "Investment Banker / Financial Analyst",
            "Civil Services Officer (IAS / IPS / IFS) via UPSC",
            "ESG Analyst / Sustainability Consultant",
            "Forensic Accountant / Fraud Examiner",
            "Business Analyst",
            "Banking Officer / Bank Manager (IBPS/SBI)",
            "Marketing Manager / Digital Marketer",
            "Human Resources Manager / HR Professional",
            "Entrepreneur / Business Owner",
        ],
    },

    "Arts": {
        "core": [
            # -- Media & Communication --
            {"title": "Journalist / News Reporter", "salary_range": "₹2-8 LPA", "demand": "Medium", "skills": ["Writing", "Interviewing", "Research", "Communication"], "education": "BA Journalism, B.A Communications", "growth": "8-10% annual growth", "specializations": ["Print Media", "Digital Journalism", "Broadcast Journalism"], "job_stability": "Medium"},
            {"title": "Content Writer / Copywriter", "salary_range": "₹1.5-6 LPA", "demand": "Very High", "skills": ["Writing", "Creativity", "SEO Knowledge", "Communication"], "education": "B.A English, Journalism, Diploma in Content Writing", "growth": "15-20% annual growth", "specializations": ["Technical Writing", "SEO Writing", "Creative Writing", "Advertising"], "job_stability": "High"},
            {"title": "Graphic Designer / UI-UX Designer", "salary_range": "₹2-10 LPA", "demand": "Very High", "skills": ["Design Tools", "Creativity", "Visual Communication", "Problem Solving"], "education": "BFA, Diploma in Graphic Design, B.Design", "growth": "15-20% annual growth", "specializations": ["Web Design", "UI/UX", "Brand Design", "Motion Graphics"], "job_stability": "High"},
            {"title": "Digital Marketer", "salary_range": "₹2-10 LPA", "demand": "Very High", "skills": ["Digital Strategy", "Analytics", "Social Media", "Content Marketing"], "education": "BA, Digital Marketing Certifications", "growth": "18-22% annual growth", "specializations": ["Social Media Marketing", "SEO/SEM", "Email Marketing"], "job_stability": "High"},
            # -- Social Sciences --
            {"title": "Teacher / Educator", "salary_range": "₹2-8 LPA", "demand": "High", "skills": ["Communication", "Patience", "Subject Knowledge", "Mentorship"], "education": "B.A (Subject), BEd, MEd", "growth": "5-8% annual growth", "specializations": ["School Teaching", "Higher Education", "Online Tutoring", "Coaching"], "job_stability": "Very High"},
            {"title": "Psychologist / Counselor", "salary_range": "₹2-8 LPA", "demand": "High", "skills": ["Empathy", "Communication", "Problem Solving", "Research"], "education": "BA Psychology, M.Sc Psychology", "growth": "10-15% annual growth", "specializations": ["Clinical Psychology", "Counseling", "Organizational Psychology"], "job_stability": "High"},
            {"title": "Lawyer / Advocate", "salary_range": "₹3-20 LPA", "demand": "Medium-High", "skills": ["Legal Knowledge", "Argumentation", "Research", "Negotiation"], "education": "BA LLB, BA + LLM, BBA LLB", "growth": "8-12% annual growth", "specializations": ["Criminal Law", "Corporate Law", "Family Law", "IP Law"], "job_stability": "High"},
            {"title": "Social Worker / NGO Professional", "salary_range": "₹1.5-5 LPA", "demand": "Medium", "skills": ["Empathy", "Community Engagement", "Problem Solving", "Leadership"], "education": "BA Social Work, MSW", "growth": "8-12% annual growth", "specializations": ["Community Development", "Child Welfare", "Health & Wellness"], "job_stability": "Medium-High"},
            {"title": "Filmmaker / Video Producer", "salary_range": "₹2-12 LPA", "demand": "High", "skills": ["Creativity", "Technical Skills", "Storytelling", "Direction"], "education": "BA Films, BFA, PG Diploma in Film Making", "growth": "12-18% annual growth", "specializations": ["Documentary", "Corporate Videos", "Web Series", "Advertising"], "job_stability": "Medium-High"},
            # -- Rare & Niche (Arts) --
            {"title": "Urban Planner / City Development Expert", "salary_range": "₹4-18 LPA", "demand": "High — India's Smart Cities Mission creating huge demand", "skills": ["GIS Mapping", "Community Planning", "Policy Analysis", "Architecture Knowledge"], "education": "B.Planning (SPA Delhi/Mumbai/Bhopal), BArch + Urban Planning specialization", "growth": "20-25% — India building 100 smart cities", "specializations": ["Smart Cities", "Transportation Planning", "Heritage Zones", "Housing Policy"], "job_stability": "High"},
            {"title": "Sports Psychologist / Sports Scientist", "salary_range": "₹3-15 LPA", "demand": "High — post-COVID India investing heavily in sports (Khelo India)", "skills": ["Psychology", "Biomechanics", "Nutrition Science", "Sports Analytics"], "education": "BSc Sports Science / BA Psychology + M.Sc Sports Psychology", "growth": "25-30% — every national team now has sports scientists", "specializations": ["Mental Performance Coaching", "Injury Rehabilitation", "Talent Identification"], "job_stability": "Medium-High"},
            {"title": "Patent Attorney / IP Lawyer", "salary_range": "₹6-30 LPA", "demand": "Very High — India has only ~7,000 registered patent agents", "skills": ["Patent Law", "Technical Knowledge", "Legal Writing", "Negotiation"], "education": "BA LLB or B.Tech + LLB + Patent Agent Exam (CGPDTM)", "growth": "30-35% — IPO filings up 400% in India since 2018", "specializations": ["Pharmaceutical Patents", "Tech Patents", "Trademark", "Copyright"], "job_stability": "Very High"},
            {"title": "UX Researcher / Human Factors Engineer", "salary_range": "₹6-20 LPA", "demand": "Very High — among the most shortage-affected roles in tech", "skills": ["User Research", "Psychology", "Data Analysis", "Prototyping", "Communication"], "education": "BA Psychology / Cognitive Science / HCI + Portfolio", "growth": "Every tech company hiring UX researchers — massive talent shortage", "specializations": ["Product Research", "Accessibility", "Voice UI", "Healthcare UX"], "job_stability": "High"},
            {"title": "International Development / Policy Analyst", "salary_range": "₹4-20 LPA (UN/World Bank: ₹15-50 LPA)", "demand": "Medium-High — UN, UNDP, World Bank, ADB hiring Indians", "skills": ["Policy Research", "Economics", "Data Analysis", "Report Writing", "Multilingual"], "education": "BA Economics/Political Science + M.A Public Policy (JNU/Delhi/IRMA)", "growth": "India gaining more weight in multilateral organizations", "specializations": ["Education Policy", "Health Policy", "Climate Policy", "Poverty Reduction"], "job_stability": "High"},
            # -- Defense/Govt (Arts route) --
            {"title": "Civil Services Officer (IAS / IPS / IFS) via UPSC", "salary_range": "₹6-25 LPA + Perks", "demand": "High", "skills": ["Leadership", "Decision Making", "Public Administration", "Ethics", "GK"], "education": "Any Graduation (Arts) + UPSC CSE Exam", "growth": "IAS Probationer → SDM → DM → DC → Chief Secretary", "specializations": ["IAS (Administration)", "IPS (Police)", "IFS (Foreign Services)", "IRS (Revenue)"], "job_stability": "Very High"},
            {"title": "Indian Army Officer (CDS - Arts Graduate Route)", "salary_range": "₹6-18 LPA + Allowances", "demand": "Medium-High", "skills": ["Leadership", "Physical Fitness", "Discipline", "Communication"], "education": "Any Graduation (Arts) + UPSC CDS Exam + SSB Interview", "growth": "Lt → Capt → Major → Col → Brigadier → General", "specializations": ["Army Education Corps", "Army Service Corps", "Army Ordnance Corps"], "job_stability": "Very High"},
            {"title": "State Police Sub Inspector / Police Officer", "salary_range": "₹3-10 LPA + Allowances", "demand": "High", "skills": ["Law Enforcement", "Communication", "Physical Fitness", "Investigation"], "education": "Any Graduation + State Police SI Exam / SSC CPO Exam", "growth": "SI → Inspector → DSP → SP", "specializations": ["Traffic Police", "Criminal Investigation", "Cybercrime Cell", "Women Police"], "job_stability": "Very High"},
            {"title": "CRPF / BSF / CISF Paramilitary Officer", "salary_range": "₹4-12 LPA + Allowances", "demand": "High", "skills": ["Physical Fitness", "Discipline", "Leadership", "Tactical Skills"], "education": "Any Graduation + SSC CPO / CAPF Asst. Commandant Exam", "growth": "Constable → HC → ASI → SI → Inspector → DSP", "specializations": ["Border Security", "Counter Insurgency", "VIP Protection", "Industrial Security"], "job_stability": "Very High"},
            {"title": "Indian Railway Officer / Station Master (RRB)", "salary_range": "₹3-8 LPA", "demand": "High", "skills": ["Management", "Communication", "Problem Solving"], "education": "Any Graduation + RRB NTPC / RRB Group D Exam", "growth": "Junior Officer → Senior Officer → AGM → GM", "specializations": ["Station Management", "Traffic Management", "Commercial Department"], "job_stability": "Very High"},
        ],
        "recommended": [
            "Civil Services Officer (IAS / IPS / IFS) via UPSC",
            "Lawyer / Advocate",
            "Urban Planner / City Development Expert",
            "Patent Attorney / IP Lawyer",
            "UX Researcher / Human Factors Engineer",
            "Sports Psychologist / Sports Scientist",
            "International Development / Policy Analyst",
            "Psychologist / Counselor",
            "Teacher / Educator",
            "State Police Sub Inspector / Police Officer",
            "Content Writer / Copywriter",
            "Digital Marketer",
        ],
    },

    "Defense": {
        "core": [
            {"title": "Indian Army Officer (NDA / CDS / TES)", "salary_range": "₹6-18 LPA + Allowances + Pension", "demand": "High", "skills": ["Leadership", "Physical Fitness", "Discipline", "Strategy", "Teamwork"], "education": "NDA after 12th (Science/Arts); CDS after graduation; TES for B.Tech", "growth": "2nd Lt → Lt → Capt → Major → Lt Col → Col → Brigadier → Major General → General", "specializations": ["Infantry", "Artillery", "Armoured Corps", "Engineers", "Army Medical", "Signals"], "job_stability": "Very High"},
            {"title": "Indian Navy Officer (NDA / SSC / PC)", "salary_range": "₹6-18 LPA + Allowances + Pension", "demand": "Medium-High", "skills": ["Navigation", "Engineering", "Leadership", "Physical Fitness"], "education": "NDA after 12th PCM; SSC Exec/Tech for Graduates", "growth": "Sub-Lt → Lt → Lt-Cdr → Commander → Captain → Commodore → Admiral", "specializations": ["Executive Branch", "Engineering Branch", "Electrical Branch", "Submarine Arm"], "job_stability": "Very High"},
            {"title": "Indian Air Force Officer (NDA / AFCAT / AEC)", "salary_range": "₹6-20 LPA + Allowances + Pension", "demand": "Medium-High", "skills": ["Technical Aptitude", "Situational Awareness", "Decision Making", "Aeronautics"], "education": "NDA after 12th PCM; AFCAT for Graduates; AEC for PG/Tech", "growth": "Flying Officer → Flt Lt → Sqn Ldr → Wing Cdr → Gp Capt → Air Marshal", "specializations": ["Flying (Fighter/Transport)", "Technical", "Ground Duty Admin", "Education"], "job_stability": "Very High"},
            {"title": "State Police (Sub Inspector / Inspector)", "salary_range": "₹3-10 LPA + Allowances", "demand": "High", "skills": ["Law Enforcement", "Investigation", "Physical Fitness", "Communication"], "education": "Graduation + State PCS Exam / SSC CPO (for SI at central level)", "growth": "SI → Inspector → DSP → SP → DIG → IG → DGP", "specializations": ["CID", "Crime Branch", "Cybercrime", "Traffic", "Anti-Terrorism Squad"], "job_stability": "Very High"},
            {"title": "CRPF / BSF / CISF / ITBP / NSG Officer", "salary_range": "₹4-15 LPA + Allowances", "demand": "High", "skills": ["Physical Fitness", "Tactical Skills", "Discipline", "Leadership"], "education": "Graduation + SSC CPO or UPSC CAPF (Asst. Commandant)", "growth": "Asst. Commandant → Dy Commandant → Commandant → DIG → IG → DG", "specializations": ["Border Security", "VIP Protection", "Counter-Insurgency", "Industrial Security"], "job_stability": "Very High"},
            {"title": "IPS (Indian Police Service) Officer", "salary_range": "₹8-25 LPA + Perks", "demand": "High", "skills": ["Leadership", "Law", "Administration", "Crisis Management"], "education": "Any Graduation + UPSC Civil Services Exam (IPS Cadre)", "growth": "Asst SP → SP → SSP → DIG → IG → ADGP → DGP", "specializations": ["State Police", "CBI", "Intelligence Bureau (IB)", "RAW"], "job_stability": "Very High"},
            {"title": "Agniveer / Short Service Military Personnel", "salary_range": "₹2-6 LPA + Allowances", "demand": "Very High", "skills": ["Physical Fitness", "Basic Combat Training", "Technical Skills"], "education": "10th / 12th + Army/Navy/Air Force Agniveer Rally", "growth": "Agniveer (4 years) → Can join as permanent soldier (25%) or civilian jobs with preference", "specializations": ["Agniveer General Duty", "Agniveer Technical", "Agniveer Clerk/Storekeeper"], "job_stability": "Medium (4-year scheme)"},
            {"title": "Indian Coast Guard Officer / Navik", "salary_range": "₹4-15 LPA + Allowances", "demand": "Medium", "skills": ["Maritime Operations", "Navigation", "Search & Rescue", "Seamanship"], "education": "10+2 PCM for Navik; Graduation + CGEPT for Officer", "growth": "Navik → Petty Officer → Chief Petty Officer → Master Chief → Officer", "specializations": ["General Duty (Seaman)", "Domestic Branch", "Mechanical", "Store"], "job_stability": "Very High"},
            {"title": "Merchant Navy Officer / Marine Officer", "salary_range": "₹8-60 LPA (tax-free at sea)", "demand": "High — India is world's 7th largest maritime nation; massive shortage", "skills": ["Navigation", "Ship Operations", "Leadership", "Engineering"], "education": "B.Sc Nautical Science (DMET)/ B.Tech Marine Engineering + 12th PCM", "growth": "India needs 10x more merchant navy officers by 2030", "specializations": ["Deck Officer (Captain route)", "Marine Engineer (Chief Engineer route)", "Electro-Technical Officer"], "job_stability": "Very High"},
        ],
        "recommended": [
            "Indian Army Officer (NDA / CDS / TES)",
            "IPS (Indian Police Service) Officer",
            "Indian Air Force Officer (NDA / AFCAT / AEC)",
            "State Police (Sub Inspector / Inspector)",
            "CRPF / BSF / CISF / ITBP / NSG Officer",
            "Indian Navy Officer (NDA / SSC / PC)",
            "Merchant Navy Officer / Marine Officer",
            "Agniveer / Short Service Military Personnel",
            "Indian Coast Guard Officer / Navik",
        ],
    },
}


def get_careers_by_stream(stream: str) -> list:
    if stream in CAREERS_DATABASE:
        return CAREERS_DATABASE[stream]["core"]
    return []


def get_recommended_careers(
    stream: str,
    specialization_interest: str = "",
    risk_tolerance: str = "moderate",
    key_strengths: str = "",
    people_interaction: str = "moderate",
    career_drivers: str = "",
    defense_interest: str = "",
    work_environment: str = "",
) -> list:
    """
    Get recommended careers based on multiple factors.
    Returns top 8 career options tailored to student profile.
    """
    if stream not in CAREERS_DATABASE:
        return []

    all_careers = CAREERS_DATABASE[stream]["core"]
    recommended_careers = CAREERS_DATABASE[stream]["recommended"]
    result = [c for c in all_careers if c["title"] in recommended_careers]

    # ---- Defense interest ----
    def_lower = defense_interest.lower()
    if any(kw in def_lower for kw in ["army", "navy", "air force", "police", "nda", "crpf", "bsf", "cisf", "defense", "paramilitary", "very interested"]):
        defense_careers = [c for c in all_careers if any(
            kw in c["title"].lower() for kw in ["army", "navy", "air force", "police", "nda", "crpf", "bsf", "cisf", "ips", "ias", "agniveer", "coast guard", "merchant navy"]
        )]
        defense_stream = CAREERS_DATABASE.get("Defense", {}).get("core", [])[:4]
        result = defense_careers + defense_stream + result

    # ---- Work environment ----
    env_lower = work_environment.lower()
    if "outdoor" in env_lower or "field" in env_lower:
        outdoor_careers = [c for c in all_careers if any(
            kw in c["title"].lower() for kw in ["army", "navy", "air force", "police", "marine", "pilot", "coast guard", "merchant navy", "forensic"]
        )]
        result.extend(outdoor_careers)
    elif "lab" in env_lower or "research" in env_lower:
        lab_careers = [c for c in all_careers if any(
            kw in c["title"].lower() for kw in ["scientist", "researcher", "quantum", "genetic", "forensic", "isro", "drdo"]
        )]
        result.extend(lab_careers)

    # ---- Specialization interest ----
    spec_lower = specialization_interest.lower()
    if "actuarial" in spec_lower or "insurance" in spec_lower:
        actuarial = [c for c in all_careers if "actuarial" in c["title"].lower()]
        result.extend(actuarial)
    if "quant" in spec_lower or "finance" in spec_lower or "math" in spec_lower:
        quant = [c for c in all_careers if "quantitative" in c["title"].lower() or "quant" in c["title"].lower()]
        result.extend(quant)
    if "blockchain" in spec_lower or "crypto" in spec_lower or "web3" in spec_lower:
        blockchain = [c for c in all_careers if "blockchain" in c["title"].lower()]
        result.extend(blockchain)
    if "space" in spec_lower or "aerospace" in spec_lower or "aviation" in spec_lower:
        space = [c for c in all_careers if any(kw in c["title"].lower() for kw in ["space", "pilot", "aerospace", "isro", "navy", "air force"])]
        result.extend(space)

    # ---- Risk tolerance ----
    if "high" in risk_tolerance:
        result.extend([c for c in all_careers if "entrepreneur" in c["title"].lower()])

    # ---- People interaction ----
    if "high" in people_interaction:
        result.extend([c for c in all_careers if any(kw in c["title"].lower() for kw in ["manager", "consultant", "trainer", "counselor", "social worker", "hr", "teacher", "police", "officer"])])
    elif "low" in people_interaction:
        result.extend([c for c in all_careers if any(kw in c["title"].lower() for kw in ["developer", "scientist", "analyst", "researcher", "designer", "quantum", "blockchain"])])

    # ---- Career drivers ----
    drivers = career_drivers.lower()
    if "money" in drivers or "salary" in drivers:
        result.sort(key=lambda x: x["salary_range"], reverse=True)
    if "impact" in drivers or "helping" in drivers or "service" in drivers:
        result.extend([c for c in all_careers if any(kw in c["title"].lower() for kw in ["counselor", "teacher", "social worker", "doctor", "psychologist", "police", "ias", "ips"])])

    # Dedup
    seen = set()
    unique = []
    for c in result:
        if c["title"] not in seen:
            seen.add(c["title"])
            unique.append(c)
    return unique[:8]


def search_career_by_title(title: str) -> dict | None:
    for stream, data in CAREERS_DATABASE.items():
        for career in data["core"]:
            if career["title"].lower() == title.lower():
                return {**career, "stream": stream}
    return None


def get_career_path_details(stream: str, career_interest: str = "") -> dict:
    career = search_career_by_title(career_interest)
    if career:
        return career
    return {"title": "Career Path", "salary_range": "Varies", "demand": "Check market demand", "skills": ["TBD"], "education": "Check educational requirements", "growth": "Varies", "specializations": ["Various"], "job_stability": "Depends on role", "stream": stream}
