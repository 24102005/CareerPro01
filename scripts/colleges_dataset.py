"""
Comprehensive College Dataset — India
60+ colleges across all major regions, streams, and fee ranges
Includes: region, state, fee_range, annual_fees, scholarship_available fields
for income-based and location-based filtering.
"""

COLLEGES_DATABASE = [

    # ====== JAMMU & KASHMIR ======
    {"id": "jk_001", "name": "SP College Srinagar", "location": "Srinagar, J&K", "region": "Jammu & Kashmir", "state": "Jammu & Kashmir", "stream": "Arts", "specialties": ["Political Science", "History", "English", "Sociology"], "courses": ["B.A Political Science", "B.A History", "B.A English"], "rating": 4.0, "type": "Government", "fee_range": "low", "annual_fees": "₹4,000-8,000/year", "scholarship_available": True},
    {"id": "jk_002", "name": "Government College for Women Srinagar", "location": "Srinagar, J&K", "region": "Jammu & Kashmir", "state": "Jammu & Kashmir", "stream": "Science", "specialties": ["Physics", "Chemistry", "Biology", "Mathematics"], "courses": ["B.Sc Physics", "B.Sc Chemistry", "B.Sc Biology"], "rating": 4.2, "type": "Government", "fee_range": "low", "annual_fees": "₹5,000-10,000/year", "scholarship_available": True},
    {"id": "jk_003", "name": "GCET Jammu", "location": "Jammu, J&K", "region": "Jammu & Kashmir", "state": "Jammu & Kashmir", "stream": "Science", "specialties": ["CSE", "Civil Engineering", "Mechanical", "Electrical"], "courses": ["B.Tech CSE", "B.Tech Civil", "B.Tech Mechanical", "B.Tech Electrical"], "rating": 4.5, "type": "Government", "fee_range": "low", "annual_fees": "₹15,000-25,000/year", "scholarship_available": True},
    {"id": "jk_004", "name": "Government College Jammu", "location": "Jammu, J&K", "region": "Jammu & Kashmir", "state": "Jammu & Kashmir", "stream": "Commerce", "specialties": ["Accounting", "Business Administration", "Economics", "Finance"], "courses": ["B.Com", "BBA", "B.Com Honors"], "rating": 4.1, "type": "Government", "fee_range": "low", "annual_fees": "₹4,000-8,000/year", "scholarship_available": True},
    {"id": "jk_005", "name": "University of Jammu", "location": "Jammu, J&K", "region": "Jammu & Kashmir", "state": "Jammu & Kashmir", "stream": "Arts", "specialties": ["Law", "Social Work", "Sociology", "History", "Political Science"], "courses": ["BA LLB", "BA Social Work", "B.A Honors"], "rating": 4.1, "type": "Government", "fee_range": "low", "annual_fees": "₹6,000-12,000/year", "scholarship_available": True},

    # ====== DELHI / NCR ======
    {"id": "dl_001", "name": "IIT Delhi", "location": "Delhi", "region": "Northern India", "state": "Delhi", "stream": "Science", "specialties": ["CSE", "Electronics", "Mechanical", "Civil", "Chemical"], "courses": ["B.Tech CSE", "B.Tech ECE", "B.Tech Mechanical", "B.Tech Chemical"], "rating": 4.9, "type": "Premier Institute", "fee_range": "medium", "annual_fees": "₹2,20,000/year", "scholarship_available": True},
    {"id": "dl_002", "name": "Miranda House, Delhi University", "location": "Delhi", "region": "Northern India", "state": "Delhi", "stream": "Arts", "specialties": ["English", "History", "Psychology", "Economics", "Philosophy"], "courses": ["B.A English (Hons)", "B.A History (Hons)", "B.A Psychology (Hons)"], "rating": 4.7, "type": "Government", "fee_range": "low", "annual_fees": "₹18,000-25,000/year", "scholarship_available": True},
    {"id": "dl_003", "name": "Ramjas College, Delhi University", "location": "Delhi", "region": "Northern India", "state": "Delhi", "stream": "Commerce", "specialties": ["Accounting", "Management", "Economics", "Finance"], "courses": ["B.Com (Hons)", "BA Economics (Hons)", "BBA"], "rating": 4.5, "type": "Government", "fee_range": "low", "annual_fees": "₹18,000-25,000/year", "scholarship_available": True},
    {"id": "dl_004", "name": "Lady Shri Ram College, Delhi University", "location": "Delhi", "region": "Northern India", "state": "Delhi", "stream": "Arts", "specialties": ["Economics", "Political Science", "English", "Journalism"], "courses": ["BA Economics (Hons)", "BA Political Science", "BA English (Hons)", "BA Journalism"], "rating": 4.8, "type": "Government", "fee_range": "low", "annual_fees": "₹20,000-28,000/year", "scholarship_available": True},
    {"id": "dl_005", "name": "Shri Ram College of Commerce (SRCC)", "location": "Delhi", "region": "Northern India", "state": "Delhi", "stream": "Commerce", "specialties": ["Commerce", "Economics", "Business Studies"], "courses": ["B.Com (Hons)", "BA Economics (Hons)"], "rating": 4.8, "type": "Government", "fee_range": "low", "annual_fees": "₹22,000-30,000/year", "scholarship_available": True},
    {"id": "dl_006", "name": "Delhi College of Engineering (DTU)", "location": "Delhi", "region": "Northern India", "state": "Delhi", "stream": "Science", "specialties": ["CSE", "IT", "Electronics", "Civil", "Mechanical"], "courses": ["B.Tech CSE", "B.Tech IT", "B.Tech ECE", "B.Tech Civil"], "rating": 4.6, "type": "Government", "fee_range": "medium", "annual_fees": "₹1,50,000/year", "scholarship_available": True},
    {"id": "dl_007", "name": "DU Faculty of Law", "location": "Delhi", "region": "Northern India", "state": "Delhi", "stream": "Arts", "specialties": ["Law", "Corporate Law", "Criminal Law"], "courses": ["BA LLB (5-Year)", "LLM", "LLB (3-Year)"], "rating": 4.6, "type": "Government", "fee_range": "low", "annual_fees": "₹15,000-22,000/year", "scholarship_available": True},

    # ====== MUMBAI / MAHARASHTRA ======
    {"id": "mum_001", "name": "IIT Bombay", "location": "Mumbai, Maharashtra", "region": "Western India", "state": "Maharashtra", "stream": "Science", "specialties": ["CSE", "Electrical", "Mechanical", "Aerospace", "Chemical"], "courses": ["B.Tech CSE", "B.Tech EE", "B.Tech Mechanical", "B.Tech Aerospace"], "rating": 4.9, "type": "Premier Institute", "fee_range": "medium", "annual_fees": "₹2,28,650/year", "scholarship_available": True},
    {"id": "mum_002", "name": "Jai Hind College", "location": "Mumbai, Maharashtra", "region": "Western India", "state": "Maharashtra", "stream": "Arts", "specialties": ["English", "Economics", "Psychology", "Sociology"], "courses": ["B.A English (Hons)", "B.A Economics", "B.A Psychology"], "rating": 4.4, "type": "Private", "fee_range": "medium", "annual_fees": "₹50,000-80,000/year", "scholarship_available": True},
    {"id": "mum_003", "name": "Narsee Monjee Institute (NMIMS)", "location": "Mumbai, Maharashtra", "region": "Western India", "state": "Maharashtra", "stream": "Commerce", "specialties": ["Management", "Finance", "Accounting", "Business"], "courses": ["BBA", "B.Com", "Integrated MBA"], "rating": 4.6, "type": "Deemed", "fee_range": "premium", "annual_fees": "₹3,50,000-5,50,000/year", "scholarship_available": True},
    {"id": "mum_004", "name": "St. Xavier's College Mumbai", "location": "Mumbai, Maharashtra", "region": "Western India", "state": "Maharashtra", "stream": "Science", "specialties": ["Life Sciences", "Microbiology", "Physics", "Chemistry", "Computer Science"], "courses": ["B.Sc Life Sciences", "B.Sc Microbiology", "B.Sc Computer Science"], "rating": 4.7, "type": "Autonomous", "fee_range": "medium", "annual_fees": "₹60,000-1,00,000/year", "scholarship_available": True},
    {"id": "mum_005", "name": "Mumbai University Institute of Distance & Open Learning", "location": "Mumbai, Maharashtra", "region": "Western India", "state": "Maharashtra", "stream": "Commerce", "specialties": ["Commerce", "Management", "Accounting"], "courses": ["B.Com", "BMS", "BhM"], "rating": 3.9, "type": "Government", "fee_range": "low", "annual_fees": "₹8,000-15,000/year", "scholarship_available": True},

    # ====== PUNE ======
    {"id": "pune_001", "name": "College of Engineering Pune (COEP)", "location": "Pune, Maharashtra", "region": "Western India", "state": "Maharashtra", "stream": "Science", "specialties": ["Civil", "Mechanical", "Electronics", "Computer Science"], "courses": ["B.Tech Civil", "B.Tech Mechanical", "B.Tech ECE", "B.Tech CSE"], "rating": 4.7, "type": "Government", "fee_range": "low", "annual_fees": "₹40,000-70,000/year", "scholarship_available": True},
    {"id": "pune_002", "name": "Fergusson College", "location": "Pune, Maharashtra", "region": "Western India", "state": "Maharashtra", "stream": "Arts", "specialties": ["English", "History", "Philosophy", "Sociology", "Economics"], "courses": ["B.A General", "B.A Honors", "B.Sc General Science"], "rating": 4.5, "type": "Government", "fee_range": "low", "annual_fees": "₹12,000-20,000/year", "scholarship_available": True},
    {"id": "pune_003", "name": "Symbiosis Institute of Business Management (SIBM)", "location": "Pune, Maharashtra", "region": "Western India", "state": "Maharashtra", "stream": "Commerce", "specialties": ["Management", "Finance", "Marketing"], "courses": ["BBA", "B.Com", "MBA"], "rating": 4.6, "type": "Deemed", "fee_range": "premium", "annual_fees": "₹3,00,000-5,00,000/year", "scholarship_available": True},
    {"id": "pune_004", "name": "MIT Pune", "location": "Pune, Maharashtra", "region": "Western India", "state": "Maharashtra", "stream": "Science", "specialties": ["CSE", "IT", "Electronics", "Mechanical"], "courses": ["B.Tech CSE", "B.Tech IT", "B.Tech ECE"], "rating": 4.3, "type": "Private", "fee_range": "high", "annual_fees": "₹1,50,000-2,50,000/year", "scholarship_available": True},

    # ====== BANGALORE / KARNATAKA ======
    {"id": "bang_001", "name": "Indian Institute of Science (IISc)", "location": "Bangalore, Karnataka", "region": "Southern India", "state": "Karnataka", "stream": "Science", "specialties": ["Computer Science", "Electrical Engineering", "Aerospace", "Physics", "Mathematics"], "courses": ["B.Sc Research (Physics)", "B.Sc Research (Mathematics)", "B.Sc Research (CS)"], "rating": 4.9, "type": "Premier Institute", "fee_range": "low", "annual_fees": "₹35,000-50,000/year", "scholarship_available": True},
    {"id": "bang_002", "name": "National Law School of India University (NLSIU)", "location": "Bangalore, Karnataka", "region": "Southern India", "state": "Karnataka", "stream": "Arts", "specialties": ["Law", "Constitutional Law", "International Law", "Corporate Law"], "courses": ["BA LLB (5-Year)", "LLM"], "rating": 4.9, "type": "Government", "fee_range": "medium", "annual_fees": "₹1,50,000-2,00,000/year", "scholarship_available": True},
    {"id": "bang_003", "name": "Christ University", "location": "Bangalore, Karnataka", "region": "Southern India", "state": "Karnataka", "stream": "Commerce", "specialties": ["Finance", "Business Administration", "Economics"], "courses": ["B.Com (Hons)", "BBA", "Integrated MBA"], "rating": 4.5, "type": "Deemed", "fee_range": "high", "annual_fees": "₹1,40,000-2,20,000/year", "scholarship_available": True},
    {"id": "bang_004", "name": "St. Joseph's College", "location": "Bangalore, Karnataka", "region": "Southern India", "state": "Karnataka", "stream": "Arts", "specialties": ["English", "Philosophy", "Sociology", "History"], "courses": ["B.A English (Hons)", "B.A Philosophy (Hons)", "B.A History (Hons)"], "rating": 4.4, "type": "Private", "fee_range": "medium", "annual_fees": "₹70,000-1,00,000/year", "scholarship_available": True},
    {"id": "bang_005", "name": "PES University", "location": "Bangalore, Karnataka", "region": "Southern India", "state": "Karnataka", "stream": "Science", "specialties": ["CSE (AI & ML)", "Electronics", "Biotechnology", "Aerospace"], "courses": ["B.Tech CSE (AI)", "B.Tech ECE", "B.Tech Biotechnology", "B.Tech Aerospace"], "rating": 4.3, "type": "Deemed", "fee_range": "high", "annual_fees": "₹2,20,000-3,50,000/year", "scholarship_available": True},
    {"id": "bang_006", "name": "RV College of Engineering", "location": "Bangalore, Karnataka", "region": "Southern India", "state": "Karnataka", "stream": "Science", "specialties": ["CSE", "ISE", "Electronics", "Mechanical", "Civil"], "courses": ["B.E CSE", "B.E ISE", "B.E ECE", "B.E Mechanical"], "rating": 4.5, "type": "Private", "fee_range": "high", "annual_fees": "₹2,00,000-2,80,000/year", "scholarship_available": True},

    # ====== KOLKATA / WEST BENGAL ======
    {"id": "kol_001", "name": "Jadavpur University", "location": "Kolkata, West Bengal", "region": "Eastern India", "state": "West Bengal", "stream": "Science", "specialties": ["Engineering", "Technology", "Physics", "Chemistry", "Pharmaceutical"], "courses": ["B.Tech CSE", "B.Tech Mechanical", "B.Sc Physics (Hons)", "B.Pharma"], "rating": 4.6, "type": "Government", "fee_range": "low", "annual_fees": "₹10,000-25,000/year", "scholarship_available": True},
    {"id": "kol_002", "name": "Presidency University", "location": "Kolkata, West Bengal", "region": "Eastern India", "state": "West Bengal", "stream": "Arts", "specialties": ["Economics", "English", "History", "Political Science", "Philosophy"], "courses": ["BA Economics (Hons)", "BA English (Hons)", "BA Philosophy (Hons)"], "rating": 4.7, "type": "Government", "fee_range": "low", "annual_fees": "₹8,000-15,000/year", "scholarship_available": True},
    {"id": "kol_003", "name": "St. Xavier's College Kolkata", "location": "Kolkata, West Bengal", "region": "Eastern India", "state": "West Bengal", "stream": "Science", "specialties": ["Mathematics", "Physics", "Chemistry", "Microbiology", "Biochemistry"], "courses": ["B.Sc Mathematics (Hons)", "B.Sc Physics (Hons)", "B.Sc Microbiology"], "rating": 4.6, "type": "Autonomous", "fee_range": "medium", "annual_fees": "₹40,000-70,000/year", "scholarship_available": True},
    {"id": "kol_004", "name": "Calcutta University Law College", "location": "Kolkata, West Bengal", "region": "Eastern India", "state": "West Bengal", "stream": "Arts", "specialties": ["Law", "Criminal Law", "Constitutional Law"], "courses": ["BA LLB (5-Year)", "LLB (3-Year)"], "rating": 4.2, "type": "Government", "fee_range": "low", "annual_fees": "₹10,000-18,000/year", "scholarship_available": True},

    # ====== HYDERABAD / TELANGANA ======
    {"id": "hyd_001", "name": "IIIT Hyderabad", "location": "Hyderabad, Telangana", "region": "Southern India", "state": "Telangana", "stream": "Science", "specialties": ["Computer Science", "Electronics", "Information Technology"], "courses": ["B.Tech CSE", "B.Tech ECE", "B.Tech IT"], "rating": 4.8, "type": "Deemed", "fee_range": "medium", "annual_fees": "₹2,10,000/year", "scholarship_available": True},
    {"id": "hyd_002", "name": "University of Hyderabad", "location": "Hyderabad, Telangana", "region": "Southern India", "state": "Telangana", "stream": "Arts", "specialties": ["Linguistics", "Comparative Literature", "Communication", "Social Work"], "courses": ["MA Linguistics", "BA Comparative Literature", "MA Communication"], "rating": 4.5, "type": "Government", "fee_range": "low", "annual_fees": "₹15,000-25,000/year", "scholarship_available": True},
    {"id": "hyd_003", "name": "NALSAR University of Law", "location": "Hyderabad, Telangana", "region": "Southern India", "state": "Telangana", "stream": "Arts", "specialties": ["Law", "Corporate Law", "IPR", "International Law"], "courses": ["BA LLB (5-Year)", "LLM"], "rating": 4.7, "type": "Government", "fee_range": "medium", "annual_fees": "₹1,30,000-1,80,000/year", "scholarship_available": True},
    {"id": "hyd_004", "name": "Osmania University", "location": "Hyderabad, Telangana", "region": "Southern India", "state": "Telangana", "stream": "Commerce", "specialties": ["Accounting", "Finance", "Business Administration"], "courses": ["B.Com (Hons)", "BBA", "CA Foundation"], "rating": 4.2, "type": "Government", "fee_range": "low", "annual_fees": "₹12,000-20,000/year", "scholarship_available": True},

    # ====== CHENNAI / TAMIL NADU ======
    {"id": "tn_001", "name": "IIT Madras", "location": "Chennai, Tamil Nadu", "region": "Southern India", "state": "Tamil Nadu", "stream": "Science", "specialties": ["CSE", "Electrical", "Mechanical", "Aerospace", "Ocean Engineering"], "courses": ["B.Tech CSE", "B.Tech EE", "B.Tech Mechanical", "B.Tech Aerospace"], "rating": 4.9, "type": "Premier Institute", "fee_range": "medium", "annual_fees": "₹2,02,000/year", "scholarship_available": True},
    {"id": "tn_002", "name": "Loyola College Chennai", "location": "Chennai, Tamil Nadu", "region": "Southern India", "state": "Tamil Nadu", "stream": "Arts", "specialties": ["Economics", "English", "History", "Sociology", "Visual Communication"], "courses": ["BA Economics (Hons)", "BA English (Hons)", "BA Visual Communication"], "rating": 4.6, "type": "Autonomous", "fee_range": "medium", "annual_fees": "₹35,000-60,000/year", "scholarship_available": True},
    {"id": "tn_003", "name": "PSG College of Technology", "location": "Coimbatore, Tamil Nadu", "region": "Southern India", "state": "Tamil Nadu", "stream": "Science", "specialties": ["CSE", "Mechanical", "ECE", "IT", "Biomedical"], "courses": ["B.E CSE", "B.E Mechanical", "B.E ECE", "B.Tech Biomedical"], "rating": 4.5, "type": "Autonomous", "fee_range": "high", "annual_fees": "₹1,20,000-1,80,000/year", "scholarship_available": True},
    {"id": "tn_004", "name": "Madras Christian College", "location": "Chennai, Tamil Nadu", "region": "Southern India", "state": "Tamil Nadu", "stream": "Science", "specialties": ["Physics", "Chemistry", "Mathematics", "Computer Science", "Botany"], "courses": ["B.Sc Physics (Hons)", "B.Sc Mathematics (Hons)", "B.Sc CS (Hons)"], "rating": 4.5, "type": "Autonomous", "fee_range": "medium", "annual_fees": "₹40,000-65,000/year", "scholarship_available": True},

    # ====== KERALA ======
    {"id": "ker_001", "name": "Cochin University of Science and Technology (CUSAT)", "location": "Kochi, Kerala", "region": "Southern India", "state": "Kerala", "stream": "Science", "specialties": ["Marine Engineering", "CSE", "Electronics", "Ship Technology", "Applied Chemistry"], "courses": ["B.Tech CSE", "B.Tech Marine Engineering", "B.Tech Ship Technology", "B.Sc Applied Chemistry"], "rating": 4.5, "type": "Government", "fee_range": "low", "annual_fees": "₹20,000-35,000/year", "scholarship_available": True},
    {"id": "ker_002", "name": "Government Law College Thiruvananthapuram", "location": "Thiruvananthapuram, Kerala", "region": "Southern India", "state": "Kerala", "stream": "Arts", "specialties": ["Law", "Constitutional Law", "Family Law"], "courses": ["BA LLB (5-Year)", "LLB (3-Year)"], "rating": 4.3, "type": "Government", "fee_range": "low", "annual_fees": "₹4,000-8,000/year", "scholarship_available": True},
    {"id": "ker_003", "name": "Kerala School of Mathematics (KSoM)", "location": "Kozhikode, Kerala", "region": "Southern India", "state": "Kerala", "stream": "Science", "specialties": ["Mathematics", "Statistics", "Actuarial Science"], "courses": ["M.Sc Mathematics", "B.Sc Statistics", "B.Sc Mathematics"], "rating": 4.4, "type": "Government", "fee_range": "low", "annual_fees": "₹12,000-18,000/year", "scholarship_available": True},

    # ====== GUJARAT ======
    {"id": "guj_001", "name": "IIT Gandhinagar", "location": "Gandhinagar, Gujarat", "region": "Western India", "state": "Gujarat", "stream": "Science", "specialties": ["CSE (+ AI)", "Chemical", "Mechanical", "Electrical", "Materials Science"], "courses": ["B.Tech CSE", "B.Tech Chemical", "B.Tech Mechanical", "B.Tech Material Science"], "rating": 4.8, "type": "Premier Institute", "fee_range": "medium", "annual_fees": "₹2,18,000/year", "scholarship_available": True},
    {"id": "guj_002", "name": "HL College of Commerce", "location": "Ahmedabad, Gujarat", "region": "Western India", "state": "Gujarat", "stream": "Commerce", "specialties": ["Accountancy", "Business Administration", "Economics"], "courses": ["B.Com (Hons)", "BBA", "M.Com"], "rating": 4.2, "type": "Government", "fee_range": "low", "annual_fees": "₹8,000-15,000/year", "scholarship_available": True},
    {"id": "guj_003", "name": "Nirma University", "location": "Ahmedabad, Gujarat", "region": "Western India", "state": "Gujarat", "stream": "Science", "specialties": ["CSE", "Electronics", "Chemical", "Pharmacy", "Biotechnology"], "courses": ["B.Tech CSE", "B.Tech Chemical", "B.Pharm", "B.Tech Biotechnology"], "rating": 4.4, "type": "Deemed", "fee_range": "high", "annual_fees": "₹2,00,000-3,00,000/year", "scholarship_available": True},

    # ====== RAJASTHAN ======
    {"id": "raj_001", "name": "Malaviya National Institute of Technology (MNIT)", "location": "Jaipur, Rajasthan", "region": "Western India", "state": "Rajasthan", "stream": "Science", "specialties": ["Civil", "Electrical", "Mechanical", "CSE", "Chemical"], "courses": ["B.Tech Civil", "B.Tech EE", "B.Tech Mechanical", "B.Tech CSE"], "rating": 4.6, "type": "Government", "fee_range": "medium", "annual_fees": "₹1,25,000-1,50,000/year", "scholarship_available": True},
    {"id": "raj_002", "name": "University of Rajasthan", "location": "Jaipur, Rajasthan", "region": "Western India", "state": "Rajasthan", "stream": "Arts", "specialties": ["Political Science", "History", "Geography", "Sociology", "Hindi Literature"], "courses": ["BA Political Science", "BA History", "BA Geography"], "rating": 3.9, "type": "Government", "fee_range": "low", "annual_fees": "₹5,000-10,000/year", "scholarship_available": True},
    {"id": "raj_003", "name": "BITS Pilani", "location": "Pilani, Rajasthan", "region": "Western India", "state": "Rajasthan", "stream": "Science", "specialties": ["CSE", "Electrical", "Mechanical", "Chemical", "Pharmacy", "Economics & Finance"], "courses": ["B.E CSE", "B.E Electrical", "B.E Mechanical", "B.Pharm", "MSc Economics & Finance (Dual Degree)"], "rating": 4.8, "type": "Deemed", "fee_range": "premium", "annual_fees": "₹5,00,000-5,80,000/year", "scholarship_available": True},

    # ====== UTTAR PRADESH ======
    {"id": "up_001", "name": "IIT Kanpur", "location": "Kanpur, Uttar Pradesh", "region": "Northern India", "state": "Uttar Pradesh", "stream": "Science", "specialties": ["CSE", "Physics", "Chemistry", "Aerospace", "Materials Science"], "courses": ["B.Tech CSE", "B.Tech Aerospace", "B.Tech Materials Science", "B.Sc Physics"], "rating": 4.9, "type": "Premier Institute", "fee_range": "medium", "annual_fees": "₹2,14,000/year", "scholarship_available": True},
    {"id": "up_002", "name": "Allahabad University", "location": "Prayagraj, Uttar Pradesh", "region": "Northern India", "state": "Uttar Pradesh", "stream": "Arts", "specialties": ["Political Science", "History", "English", "Sociology", "Economics"], "courses": ["BA Political Science (Hons)", "BA History (Hons)", "BA English (Hons)"], "rating": 4.2, "type": "Government", "fee_range": "low", "annual_fees": "₹6,000-12,000/year", "scholarship_available": True},
    {"id": "up_003", "name": "Banaras Hindu University (BHU)", "location": "Varanasi, Uttar Pradesh", "region": "Northern India", "state": "Uttar Pradesh", "stream": "Science", "specialties": ["Agriculture", "Engineering", "Medical", "Science", "Technology"], "courses": ["B.Tech CSE", "MBBS", "B.Sc Physics", "B.Sc Agriculture"], "rating": 4.6, "type": "Government", "fee_range": "low", "annual_fees": "₹8,000-30,000/year", "scholarship_available": True},
    {"id": "up_004", "name": "Lucknow University", "location": "Lucknow, Uttar Pradesh", "region": "Northern India", "state": "Uttar Pradesh", "stream": "Commerce", "specialties": ["Commerce", "Business Management", "Economics", "Financial Studies"], "courses": ["B.Com (Hons)", "BBA", "MBA Integrated"], "rating": 4.0, "type": "Government", "fee_range": "low", "annual_fees": "₹5,000-12,000/year", "scholarship_available": True},

    # ====== CHANDIGARH / PUNJAB / HARYANA ======
    {"id": "chd_001", "name": "Panjab University", "location": "Chandigarh", "region": "Northern India", "state": "Punjab", "stream": "Science", "specialties": ["Physics", "Chemistry", "Mathematics", "Computer Science", "Microbiology"], "courses": ["B.Sc Physics (Hons)", "B.Sc Chemistry (Hons)", "B.Sc Computer Science"], "rating": 4.4, "type": "Government", "fee_range": "low", "annual_fees": "₹10,000-18,000/year", "scholarship_available": True},
    {"id": "chd_002", "name": "Post Graduate Institute of Medical Education & Research (PGIMER)", "location": "Chandigarh", "region": "Northern India", "state": "Punjab", "stream": "Science", "specialties": ["Medicine", "Surgery", "Pediatrics", "Psychiatry", "Radiology"], "courses": ["MBBS", "MD (Specializations)", "MS Surgical"], "rating": 4.9, "type": "Premier Institute", "fee_range": "low", "annual_fees": "₹15,000-25,000/year", "scholarship_available": True},
    {"id": "chd_003", "name": "Thapar Institute of Engineering and Technology", "location": "Patiala, Punjab", "region": "Northern India", "state": "Punjab", "stream": "Science", "specialties": ["CSE (Data Science)", "Mechanical", "Civil", "Electronics"], "courses": ["B.E CSE (Data Science)", "B.E Mechanical", "B.E Civil", "B.E ECE"], "rating": 4.5, "type": "Deemed", "fee_range": "high", "annual_fees": "₹2,50,000-3,50,000/year", "scholarship_available": True},

    # ====== JAIPUR / RAJASTHAN ======
    {"id": "jpr_002", "name": "Maharaja College Jaipur", "location": "Jaipur, Rajasthan", "region": "Western India", "state": "Rajasthan", "stream": "Arts", "specialties": ["Hindi", "English", "History", "Geography", "Sociology"], "courses": ["B.A General", "B.A Honors"], "rating": 4.0, "type": "Government", "fee_range": "low", "annual_fees": "₹4,000-8,000/year", "scholarship_available": True},
    {"id": "jpr_003", "name": "JECRC University Jaipur", "location": "Jaipur, Rajasthan", "region": "Western India", "state": "Rajasthan", "stream": "Science", "specialties": ["CSE (AI/ML)", "Data Science", "Electronics", "Mechanical"], "courses": ["B.Tech CSE (AI/ML)", "B.Tech Data Science", "B.Tech ECE"], "rating": 4.1, "type": "Private", "fee_range": "high", "annual_fees": "₹1,20,000-1,80,000/year", "scholarship_available": True},

    # ====== NORTH-EAST INDIA ======
    {"id": "guw_001", "name": "IIT Guwahati", "location": "Guwahati, Assam", "region": "North-East India", "state": "Assam", "stream": "Science", "specialties": ["CSE", "Electrical", "Mechanical", "Biotechnology", "Design"], "courses": ["B.Tech CSE", "B.Tech EE", "B.Tech Mechanical", "B.Tech Biotechnology"], "rating": 4.8, "type": "Premier Institute", "fee_range": "medium", "annual_fees": "₹2,08,700/year", "scholarship_available": True},
    {"id": "guw_002", "name": "Cotton University", "location": "Guwahati, Assam", "region": "North-East India", "state": "Assam", "stream": "Arts", "specialties": ["Assamese", "English", "History", "Political Science", "Economics"], "courses": ["BA General", "BA Honors", "B.Sc General Science"], "rating": 4.1, "type": "Government", "fee_range": "low", "annual_fees": "₹4,000-8,000/year", "scholarship_available": True},
    {"id": "guw_003", "name": "Gauhati University", "location": "Guwahati, Assam", "region": "North-East India", "state": "Assam", "stream": "Commerce", "specialties": ["Commerce", "Management", "Statistics", "Actuarial Science"], "courses": ["B.Com (Hons)", "BBA", "B.Sc Statistics"], "rating": 4.0, "type": "Government", "fee_range": "low", "annual_fees": "₹5,000-10,000/year", "scholarship_available": True},

    # ====== UTTARAKHAND / HIMACHAL PRADESH ======
    {"id": "uk_001", "name": "IIT Roorkee", "location": "Roorkee, Uttarakhand", "region": "Northern India", "state": "Uttarakhand", "stream": "Science", "specialties": ["Civil", "CSE", "Electrical", "Mechanical", "Earthquake Engineering"], "courses": ["B.Tech CSE", "B.Tech Civil", "B.Tech EE", "B.Tech Earthquake Engineering"], "rating": 4.8, "type": "Premier Institute", "fee_range": "medium", "annual_fees": "₹2,21,700/year", "scholarship_available": True},
    {"id": "hp_001", "name": "NIT Hamirpur", "location": "Hamirpur, Himachal Pradesh", "region": "Northern India", "state": "Himachal Pradesh", "stream": "Science", "specialties": ["CSE", "Electronics", "Civil", "Electrical", "Mechanical"], "courses": ["B.Tech CSE", "B.Tech ECE", "B.Tech Civil", "B.Tech Electrical"], "rating": 4.3, "type": "Government", "fee_range": "medium", "annual_fees": "₹1,25,000/year", "scholarship_available": True},

    # ====== MANAGEMENT / PREMIER BSCHOOLS ======
    {"id": "iim_001", "name": "IIM Ahmedabad", "location": "Ahmedabad, Gujarat", "region": "Western India", "state": "Gujarat", "stream": "Commerce", "specialties": ["Business Management", "Strategy", "Finance", "Marketing", "Operations"], "courses": ["PGP (MBA equivalent)", "Integrated MBA (5 Year)", "Exec MBA"], "rating": 5.0, "type": "Premier Institute", "fee_range": "premium", "annual_fees": "₹11,50,000/year", "scholarship_available": True},
    {"id": "iim_002", "name": "IIM Bangalore", "location": "Bangalore, Karnataka", "region": "Southern India", "state": "Karnataka", "stream": "Commerce", "specialties": ["Finance", "Strategy", "Marketing", "Entrepreneurship"], "courses": ["PGP (MBA)", "PGPEM", "PhD"], "rating": 5.0, "type": "Premier Institute", "fee_range": "premium", "annual_fees": "₹10,50,000/year", "scholarship_available": True},
    {"id": "iim_003", "name": "IIM Calcutta", "location": "Kolkata, West Bengal", "region": "Eastern India", "state": "West Bengal", "stream": "Commerce", "specialties": ["Finance", "Strategy", "Operations", "IT & Systems"], "courses": ["PGP MBA", "MBAEx", "PhD"], "rating": 4.9, "type": "Premier Institute", "fee_range": "premium", "annual_fees": "₹10,50,000/year", "scholarship_available": True},
    {"id": "xlri_001", "name": "XLRI - Xavier School of Management", "location": "Jamshedpur, Jharkhand", "region": "Eastern India", "state": "Jharkhand", "stream": "Commerce", "specialties": ["Human Resources", "Business Management", "GMP"], "courses": ["PGP-HRM", "PGP-BM", "GMP (General Mgmt)"], "rating": 4.8, "type": "Autonomous", "fee_range": "premium", "annual_fees": "₹24,30,000 (2-Year)", "scholarship_available": True},

    # ====== MEDICAL / AIIMS ======
    {"id": "aiims_001", "name": "AIIMS New Delhi", "location": "New Delhi", "region": "Northern India", "state": "Delhi", "stream": "Science", "specialties": ["Medicine", "Surgery", "Pediatrics", "Cardiology", "Nursing", "Paramedical"], "courses": ["MBBS", "B.Sc Nursing", "B.Sc Paramedical", "MD/MS"], "rating": 5.0, "type": "Premier Institute", "fee_range": "low", "annual_fees": "₹5,000-10,000/year", "scholarship_available": True},
    {"id": "aiims_002", "name": "AIIMS Jodhpur", "location": "Jodhpur, Rajasthan", "region": "Western India", "state": "Rajasthan", "stream": "Science", "specialties": ["Medicine", "Surgery", "Paramedical", "Nursing"], "courses": ["MBBS", "B.Sc Nursing", "MD"], "rating": 4.7, "type": "Premier Institute", "fee_range": "low", "annual_fees": "₹5,000-10,000/year", "scholarship_available": True},
    {"id": "aiims_003", "name": "AIIMS Bhopal", "location": "Bhopal, Madhya Pradesh", "region": "Central India", "state": "Madhya Pradesh", "stream": "Science", "specialties": ["Medicine", "Surgery", "Community Medicine", "Nursing"], "courses": ["MBBS", "B.Sc Nursing", "MD"], "rating": 4.6, "type": "Premier Institute", "fee_range": "low", "annual_fees": "₹5,000-10,000/year", "scholarship_available": True},

    # ====== ACTUARIAL / STATISTICS FOCUSED ======
    {"id": "stat_001", "name": "Indian Statistical Institute (ISI Kolkata)", "location": "Kolkata, West Bengal", "region": "Eastern India", "state": "West Bengal", "stream": "Science", "specialties": ["Statistics", "Mathematics", "Quantitative Economics", "Actuarial Science", "Computer Science"], "courses": ["B.Stat (Hons)", "B.Math (Hons)", "M.Stat", "M.Math"], "rating": 4.9, "type": "Premier Institute", "fee_range": "low", "annual_fees": "₹15,000-25,000/year", "scholarship_available": True},
    {"id": "stat_002", "name": "Chennai Mathematical Institute (CMI)", "location": "Chennai, Tamil Nadu", "region": "Southern India", "state": "Tamil Nadu", "stream": "Science", "specialties": ["Mathematics", "Statistics", "Computer Science", "Data Science", "Physics"], "courses": ["B.Sc Mathematics & CS", "B.Sc Statistics", "M.Sc Mathematics"], "rating": 4.8, "type": "Autonomous", "fee_range": "low", "annual_fees": "₹12,000-20,000/year", "scholarship_available": True},
    {"id": "stat_003", "name": "Amity University (Actuarial Science)", "location": "Noida, Uttar Pradesh", "region": "Northern India", "state": "Uttar Pradesh", "stream": "Commerce", "specialties": ["Actuarial Science", "Finance", "Risk Management", "Insurance"], "courses": ["B.Sc Actuarial Science", "M.Sc Actuarial Science", "B.Com (Insurance)"], "rating": 4.1, "type": "Private", "fee_range": "high", "annual_fees": "₹2,00,000-3,00,000/year", "scholarship_available": True},

    # ====== DESIGN / ARTS / MEDIA ======
    {"id": "des_001", "name": "National Institute of Design (NID Ahmedabad)", "location": "Ahmedabad, Gujarat", "region": "Western India", "state": "Gujarat", "stream": "Arts", "specialties": ["Product Design", "Graphic Design", "Animation", "UI/UX", "Industrial Design"], "courses": ["B.Des Product Design", "B.Des Graphic Design", "B.Des Animation", "B.Des UI/UX"], "rating": 4.9, "type": "Premier Institute", "fee_range": "medium", "annual_fees": "₹1,50,000-2,00,000/year", "scholarship_available": True},
    {"id": "des_002", "name": "Symbiosis Institute of Design (SID)", "location": "Pune, Maharashtra", "region": "Western India", "state": "Maharashtra", "stream": "Arts", "specialties": ["Communication Design", "Fashion Design", "Product Design", "UI/UX"], "courses": ["B.Des Communication", "B.Des Fashion", "B.Des Product", "B.Des UI/UX"], "rating": 4.4, "type": "Deemed", "fee_range": "high", "annual_fees": "₹2,00,000-3,00,000/year", "scholarship_available": True},
    {"id": "des_003", "name": "Sophia Polytechnic Mumbai", "location": "Mumbai, Maharashtra", "region": "Western India", "state": "Maharashtra", "stream": "Arts", "specialties": ["Fashion Design", "Interior Design", "Textile Design", "Graphic Design"], "courses": ["Diploma Fashion Design", "B.Des Interior Design"], "rating": 4.2, "type": "Government", "fee_range": "low", "annual_fees": "₹20,000-40,000/year", "scholarship_available": True},

    # ====== VIT / MANIPAL / SRMEEE TYPE ======
    {"id": "vit_001", "name": "VIT University Vellore", "location": "Vellore, Tamil Nadu", "region": "Southern India", "state": "Tamil Nadu", "stream": "Science", "specialties": ["CSE (AI & ML)", "Electronics", "Mechanical", "Civil", "Biomedical", "Fashion Technology"], "courses": ["B.Tech CSE (AI/ML)", "B.Tech Mechanical", "B.Tech ECE", "B.Tech Biomedical"], "rating": 4.4, "type": "Deemed", "fee_range": "high", "annual_fees": "₹1,97,000-2,97,000/year", "scholarship_available": True},
    {"id": "manipal_001", "name": "Manipal Institute of Technology", "location": "Manipal, Karnataka", "region": "Southern India", "state": "Karnataka", "stream": "Science", "specialties": ["CSE", "Mechatronics", "Aeronautical", "Biomedical", "Chemical"], "courses": ["B.Tech CSE", "B.Tech Mechatronics", "B.Tech Aeronautical", "B.Tech Biomedical"], "rating": 4.3, "type": "Deemed", "fee_range": "premium", "annual_fees": "₹3,50,000-5,00,000/year", "scholarship_available": True},
    {"id": "srmist_001", "name": "SRMIST Kattankulathur", "location": "Chennai, Tamil Nadu", "region": "Southern India", "state": "Tamil Nadu", "stream": "Science", "specialties": ["CSE (AI)", "Robotics", "Aerospace", "Electronics", "Automobile"], "courses": ["B.Tech CSE (AI)", "B.Tech Robotics", "B.Tech Aerospace", "B.Tech Automobile"], "rating": 4.2, "type": "Deemed", "fee_range": "high", "annual_fees": "₹1,80,000-2,80,000/year", "scholarship_available": True},

    # ====== ODISHA ======
    {"id": "odi_001", "name": "IIT Bhubaneswar", "location": "Bhubaneswar, Odisha", "region": "Eastern India", "state": "Odisha", "stream": "Science", "specialties": ["CSE", "Electrical", "Mechanical", "Civil", "Earth & Climate"], "courses": ["B.Tech CSE", "B.Tech EE", "B.Tech Mechanical", "B.Tech Civil"], "rating": 4.6, "type": "Premier Institute", "fee_range": "medium", "annual_fees": "₹2,16,700/year", "scholarship_available": True},
    {"id": "odi_002", "name": "Utkal University", "location": "Bhubaneswar, Odisha", "region": "Eastern India", "state": "Odisha", "stream": "Arts", "specialties": ["Odia", "History", "Political Science", "Economics", "Sociology"], "courses": ["BA Honors", "BA General", "MA Arts"], "rating": 4.0, "type": "Government", "fee_range": "low", "annual_fees": "₹4,000-8,000/year", "scholarship_available": True},
    {"id": "odi_003", "name": "Ravenshaw University", "location": "Cuttack, Odisha", "region": "Eastern India", "state": "Odisha", "stream": "Commerce", "specialties": ["Commerce", "Business Administration", "Economics", "Accounting"], "courses": ["B.Com (Hons)", "BBA", "M.Com"], "rating": 4.1, "type": "Government", "fee_range": "low", "annual_fees": "₹5,000-10,000/year", "scholarship_available": True},

    # ====== BIHAR ======
    {"id": "bih_001", "name": "NIT Patna", "location": "Patna, Bihar", "region": "Eastern India", "state": "Bihar", "stream": "Science", "specialties": ["CSE", "Electronics", "Mechanical", "Civil", "Electrical"], "courses": ["B.Tech CSE", "B.Tech ECE", "B.Tech Civil", "B.Tech EE"], "rating": 4.4, "type": "Government", "fee_range": "medium", "annual_fees": "₹1,25,000/year", "scholarship_available": True},
    {"id": "bih_002", "name": "Patna University", "location": "Patna, Bihar", "region": "Eastern India", "state": "Bihar", "stream": "Arts", "specialties": ["History", "Political Science", "Economics", "English", "Hindi"], "courses": ["BA Honors", "BA General", "MA Arts"], "rating": 4.0, "type": "Government", "fee_range": "low", "annual_fees": "₹4,000-8,000/year", "scholarship_available": True},
    {"id": "bih_003", "name": "Chandragupt Institute of Management Patna (CIMP)", "location": "Patna, Bihar", "region": "Eastern India", "state": "Bihar", "stream": "Commerce", "specialties": ["Business Management", "Finance", "Marketing", "HR"], "courses": ["PGDM (MBA equivalent)", "BBA"], "rating": 4.2, "type": "Government", "fee_range": "medium", "annual_fees": "₹1,25,000-2,00,000/year", "scholarship_available": True},

    # ====== MADHYA PRADESH ======
    {"id": "mp_001", "name": "IIT Indore", "location": "Indore, Madhya Pradesh", "region": "Central India", "state": "Madhya Pradesh", "stream": "Science", "specialties": ["CSE", "Electrical", "Mechanical", "Civil", "Astronomy"], "courses": ["B.Tech CSE", "B.Tech EE", "B.Tech Mechanical", "B.Tech Civil"], "rating": 4.7, "type": "Premier Institute", "fee_range": "medium", "annual_fees": "₹2,18,000/year", "scholarship_available": True},
    {"id": "mp_002", "name": "Devi Ahilya Vishwavidyalaya (DAVV)", "location": "Indore, Madhya Pradesh", "region": "Central India", "state": "Madhya Pradesh", "stream": "Commerce", "specialties": ["Commerce", "Management", "Computer Applications", "Finance"], "courses": ["B.Com (Hons)", "BBA", "MCA", "MBA"], "rating": 4.1, "type": "Government", "fee_range": "low", "annual_fees": "₹5,000-12,000/year", "scholarship_available": True},
    {"id": "mp_003", "name": "NLU Bhopal (Hidayatullah NLU)", "location": "Raipur, Chhattisgarh", "region": "Central India", "state": "Chhattisgarh", "stream": "Arts", "specialties": ["Law", "Corporate Law", "Criminal Law", "Constitutional Law"], "courses": ["BA LLB (5-Year)", "LLM", "B.Com LLB"], "rating": 4.3, "type": "Government", "fee_range": "medium", "annual_fees": "₹90,000-1,40,000/year", "scholarship_available": True},

    # ====== ANDHRA PRADESH ======
    {"id": "ap_001", "name": "NIT Warangal", "location": "Warangal, Telangana", "region": "Southern India", "state": "Telangana", "stream": "Science", "specialties": ["CSE", "Electronics", "Mechanical", "Chemical", "Biotechnology"], "courses": ["B.Tech CSE", "B.Tech ECE", "B.Tech Mechanical", "B.Tech Chemical"], "rating": 4.7, "type": "Government", "fee_range": "medium", "annual_fees": "₹1,25,000/year", "scholarship_available": True},
    {"id": "ap_002", "name": "Andhra University", "location": "Visakhapatnam, Andhra Pradesh", "region": "Southern India", "state": "Andhra Pradesh", "stream": "Science", "specialties": ["Marine Engineering", "Ocean Engineering", "CSE", "Pharmaceutical"], "courses": ["B.Tech Marine Engineering", "B.Tech CSE", "B.Pharma", "MBBS"], "rating": 4.2, "type": "Government", "fee_range": "low", "annual_fees": "₹8,000-20,000/year", "scholarship_available": True},
    {"id": "ap_003", "name": "GITAM University", "location": "Visakhapatnam, Andhra Pradesh", "region": "Southern India", "state": "Andhra Pradesh", "stream": "Commerce", "specialties": ["Finance", "Business Administration", "International Business", "CA Foundation"], "courses": ["B.Com (Hons)", "BBA", "MBA", "CA Foundation", "B.Com International Business"], "rating": 4.3, "type": "Deemed", "fee_range": "high", "annual_fees": "₹1,50,000-2,50,000/year", "scholarship_available": True},

    # ====== GOA ======
    {"id": "goa_001", "name": "Goa Institute of Management (GIM)", "location": "Sanquelim, Goa", "region": "Western India", "state": "Goa", "stream": "Commerce", "specialties": ["Business Management", "Big Data Analytics", "Healthcare Management"], "courses": ["PGDM (MBA)", "PGDM Big Data Analytics", "PGDM Healthcare Mgmt"], "rating": 4.5, "type": "Autonomous", "fee_range": "premium", "annual_fees": "₹7,00,000-9,00,000 (2-Year)", "scholarship_available": True},
    {"id": "goa_002", "name": "Goa University", "location": "Panaji, Goa", "region": "Western India", "state": "Goa", "stream": "Arts", "specialties": ["Portuguese", "History", "Konkani", "Political Science", "Sociology"], "courses": ["BA General", "BA Honors", "MA Arts"], "rating": 4.1, "type": "Government", "fee_range": "low", "annual_fees": "₹8,000-15,000/year", "scholarship_available": True},

    # ====== LAW COLLEGES (Multi-state) ======
    {"id": "law_001", "name": "NLU Delhi (National Law University)", "location": "New Delhi", "region": "Northern India", "state": "Delhi", "stream": "Arts", "specialties": ["Law", "Constitutional Law", "International Law", "IPR", "Criminal Law"], "courses": ["BA LLB (5-Year)", "LLM", "PhD Law"], "rating": 4.9, "type": "Government", "fee_range": "medium", "annual_fees": "₹2,20,000-2,80,000/year", "scholarship_available": True},
    {"id": "law_002", "name": "Symbiosis Law School Pune", "location": "Pune, Maharashtra", "region": "Western India", "state": "Maharashtra", "stream": "Arts", "specialties": ["Law", "Corporate Law", "Family Law", "IPR"], "courses": ["BA LLB (5-Year)", "BBA LLB", "LLM"], "rating": 4.5, "type": "Deemed", "fee_range": "premium", "annual_fees": "₹2,50,000-4,00,000/year", "scholarship_available": True},
    {"id": "law_003", "name": "Government Law College Mumbai", "location": "Mumbai, Maharashtra", "region": "Western India", "state": "Maharashtra", "stream": "Arts", "specialties": ["Law", "Criminal Law", "Corporate Law", "Civil Law"], "courses": ["BA LLB (5-Year)", "LLB (3-Year)", "LLM"], "rating": 4.4, "type": "Government", "fee_range": "low", "annual_fees": "₹8,000-15,000/year", "scholarship_available": True},
    {"id": "law_004", "name": "RMLNLU Lucknow", "location": "Lucknow, Uttar Pradesh", "region": "Northern India", "state": "Uttar Pradesh", "stream": "Arts", "specialties": ["Law", "IPR", "Criminal Law", "International Law"], "courses": ["BA LLB (5-Year)", "B.Com LLB", "LLM"], "rating": 4.4, "type": "Government", "fee_range": "medium", "annual_fees": "₹1,20,000-1,80,000/year", "scholarship_available": True},

    # ====== JOURNALISM / MASS COMMUNICATION ======
    {"id": "jmc_001", "name": "Indian Institute of Mass Communication (IIMC)", "location": "New Delhi", "region": "Northern India", "state": "Delhi", "stream": "Arts", "specialties": ["Journalism", "Radio & TV", "Advertising & PR", "Digital Media", "New Media"], "courses": ["PG Diploma Journalism", "PG Diploma Radio & TV", "PG Diploma Advertising"], "rating": 4.7, "type": "Government", "fee_range": "low", "annual_fees": "₹15,000-25,000/year", "scholarship_available": True},
    {"id": "jmc_002", "name": "Manipal School of Communication", "location": "Manipal, Karnataka", "region": "Southern India", "state": "Karnataka", "stream": "Arts", "specialties": ["Journalism", "Visual Communication", "Public Relations", "Digital Media"], "courses": ["BA Mass Communication", "BA Journalism", "BA Visual Communication"], "rating": 4.3, "type": "Deemed", "fee_range": "high", "annual_fees": "₹2,00,000-3,00,000/year", "scholarship_available": True},
    {"id": "jmc_003", "name": "Xavier Institute of Communications (XIC)", "location": "Mumbai, Maharashtra", "region": "Western India", "state": "Maharashtra", "stream": "Arts", "specialties": ["Journalism", "Advertising", "Photography", "Film & Video"], "courses": ["PG Diploma Journalism", "Certificate in Advertising", "Diploma Film & Video"], "rating": 4.5, "type": "Autonomous", "fee_range": "medium", "annual_fees": "₹70,000-1,20,000/year", "scholarship_available": True},

    # ====== FORENSIC SCIENCE ======
    {"id": "for_001", "name": "National Forensic Sciences University (NFSU)", "location": "Gandhinagar, Gujarat", "region": "Western India", "state": "Gujarat", "stream": "Science", "specialties": ["Forensic Science", "Cyber Security", "Digital Forensics", "Forensic Psychology", "Ballistics"], "courses": ["B.Sc Forensic Science", "B.Sc Digital Forensics", "B.Sc Cyber Security", "M.Sc Forensic Science"], "rating": 4.7, "type": "Government", "fee_range": "medium", "annual_fees": "₹80,000-1,50,000/year", "scholarship_available": True},
    {"id": "for_002", "name": "Osmania University Forensic Science Dept", "location": "Hyderabad, Telangana", "region": "Southern India", "state": "Telangana", "stream": "Science", "specialties": ["Forensic Chemistry", "Forensic Biology", "Document Examination"], "courses": ["M.Sc Forensic Science", "B.Sc Forensic Science"], "rating": 4.0, "type": "Government", "fee_range": "low", "annual_fees": "₹10,000-18,000/year", "scholarship_available": True},

    # ====== SOCIAL WORK / PSYCHOLOGY ======
    {"id": "sw_001", "name": "Tata Institute of Social Sciences (TISS)", "location": "Mumbai, Maharashtra", "region": "Western India", "state": "Maharashtra", "stream": "Arts", "specialties": ["Social Work", "Human Rights", "Development Studies", "Counselling", "Community Organizations"], "courses": ["BA Social Work", "MA Social Work (MSW)", "MA Development Studies"], "rating": 4.8, "type": "Deemed", "fee_range": "low", "annual_fees": "₹8,000-20,000/year", "scholarship_available": True},
    {"id": "sw_002", "name": "Jamia Millia Islamia", "location": "New Delhi", "region": "Northern India", "state": "Delhi", "stream": "Arts", "specialties": ["Social Work", "Psychology", "Mass Communication", "Education"], "courses": ["BA Social Work", "BA Psychology", "BA Journalism", "BA Education"], "rating": 4.3, "type": "Government", "fee_range": "low", "annual_fees": "₹10,000-18,000/year", "scholarship_available": True},

    # ====== AGRICULTURE / VETERINARY ======
    {"id": "agr_001", "name": "G.B. Pant University of Agriculture & Technology", "location": "Pantnagar, Uttarakhand", "region": "Northern India", "state": "Uttarakhand", "stream": "Science", "specialties": ["Agriculture", "Veterinary Science", "Forestry", "Biotechnology", "Food Science"], "courses": ["B.Sc Agriculture", "BVSc", "B.Sc Forestry", "B.Tech Food Technology"], "rating": 4.4, "type": "Government", "fee_range": "low", "annual_fees": "₹20,000-35,000/year", "scholarship_available": True},
    {"id": "agr_002", "name": "Tamil Nadu Agricultural University (TNAU)", "location": "Coimbatore, Tamil Nadu", "region": "Southern India", "state": "Tamil Nadu", "stream": "Science", "specialties": ["Agriculture", "Horticulture", "Agricultural Engineering", "Food Science"], "courses": ["B.Sc Agriculture", "B.Sc Horticulture", "B.Tech Agricultural Engineering"], "rating": 4.3, "type": "Government", "fee_range": "low", "annual_fees": "₹10,000-20,000/year", "scholarship_available": True},

    # ====== PHARMACY / PARAMEDICAL ======
    {"id": "pha_001", "name": "Jamia Hamdard (Hamdard University)", "location": "New Delhi", "region": "Northern India", "state": "Delhi", "stream": "Science", "specialties": ["Pharmacy", "Pharmaceutical Sciences", "Medical Sciences", "Nursing"], "courses": ["B.Pharm", "M.Pharm", "Pharm D", "MBBS", "B.Sc Nursing"], "rating": 4.4, "type": "Deemed", "fee_range": "medium", "annual_fees": "₹60,000-1,20,000/year", "scholarship_available": True},
    {"id": "pha_002", "name": "JSS College of Pharmacy", "location": "Mysuru, Karnataka", "region": "Southern India", "state": "Karnataka", "stream": "Science", "specialties": ["Pharmacy", "Pharmaceutical Chemistry", "Pharmacology", "Clinical Research"], "courses": ["B.Pharm", "M.Pharm", "Pharm D", "Clinical Research Diploma"], "rating": 4.5, "type": "Deemed", "fee_range": "medium", "annual_fees": "₹80,000-1,40,000/year", "scholarship_available": True},

    # ====== URBAN PLANNING / ARCHITECTURE ======
    {"id": "arch_001", "name": "School of Planning & Architecture (SPA) Delhi", "location": "New Delhi", "region": "Northern India", "state": "Delhi", "stream": "Arts", "specialties": ["Architecture", "Urban Planning", "Urban Design", "Housing", "Transport Planning"], "courses": ["B.Planning", "B.Arch", "M.Planning Urban", "M.Arch"], "rating": 4.8, "type": "Premier Institute", "fee_range": "low", "annual_fees": "₹30,000-55,000/year", "scholarship_available": True},
    {"id": "arch_002", "name": "SPA Mumbai (CEPT Ahmedabad)", "location": "Ahmedabad, Gujarat", "region": "Western India", "state": "Gujarat", "stream": "Arts", "specialties": ["Architecture", "Urban Design", "Construction Technology", "Landscape Architecture"], "courses": ["B.Arch", "B.Planning", "M.Arch", "M.Planning"], "rating": 4.7, "type": "Autonomous", "fee_range": "medium", "annual_fees": "₹1,50,000-2,50,000/year", "scholarship_available": True},

    # ====== MORE COMMERCE / CA SPECIFIC ======
    {"id": "ca_001", "name": "ICAI Western Region (CA Foundation)", "location": "Mumbai, Maharashtra", "region": "Western India", "state": "Maharashtra", "stream": "Commerce", "specialties": ["CA", "Chartered Accountancy", "Taxation", "Auditing", "Financial Reporting"], "courses": ["CA Foundation", "CA Intermediate", "CA Final"], "rating": 4.9, "type": "Autonomous", "fee_range": "low", "annual_fees": "₹9,000-15,000 (registration)", "scholarship_available": False},
    {"id": "ca_002", "name": "ICAI Northern Region (CA Foundation)", "location": "New Delhi", "region": "Northern India", "state": "Delhi", "stream": "Commerce", "specialties": ["CA", "Chartered Accountancy", "ICAI Exam Prep", "Auditing", "Taxation"], "courses": ["CA Foundation", "CA Intermediate", "CA Final"], "rating": 4.9, "type": "Autonomous", "fee_range": "low", "annual_fees": "₹9,000-15,000 (registration)", "scholarship_available": False},
    {"id": "xiss_001", "name": "Xavier Institute of Social Service (XISS)", "location": "Ranchi, Jharkhand", "region": "Eastern India", "state": "Jharkhand", "stream": "Commerce", "specialties": ["Human Resources", "Rural Management", "Finance", "Marketing"], "courses": ["PGDM HR", "PGDM Rural Management", "PGDM Finance"], "rating": 4.3, "type": "Autonomous", "fee_range": "medium", "annual_fees": "₹3,50,000 (2-Year)", "scholarship_available": True},

    # ====== SPORTS SCIENCE ======
    {"id": "sps_001", "name": "Lakshmibai National Institute of Physical Education (LNIPE)", "location": "Gwalior, Madhya Pradesh", "region": "Central India", "state": "Madhya Pradesh", "stream": "Science", "specialties": ["Sports Science", "Sports Psychology", "Physical Education", "Exercise Physiology", "Sports Nutrition"], "courses": ["B.Sc Sports Science", "B.P.Ed", "M.Sc Sports Psychology", "M.P.Ed"], "rating": 4.4, "type": "Premier Institute", "fee_range": "low", "annual_fees": "₹20,000-35,000/year", "scholarship_available": True},
    {"id": "sps_002", "name": "YMCA College of Physical Education", "location": "Chennai, Tamil Nadu", "region": "Southern India", "state": "Tamil Nadu", "stream": "Science", "specialties": ["Physical Education", "Sports Science", "Exercise Rehabilitation"], "courses": ["B.P.Ed", "M.P.Ed", "B.Sc Sports Science"], "rating": 4.2, "type": "Government", "fee_range": "low", "annual_fees": "₹12,000-20,000/year", "scholarship_available": True},

    # ====== MERCHANT NAVY / MARITIME ======
    {"id": "navy_001", "name": "Indian Maritime University (IMU)", "location": "Chennai, Tamil Nadu", "region": "Southern India", "state": "Tamil Nadu", "stream": "Science", "specialties": ["Merchant Navy", "Marine Engineering", "Nautical Science", "Port Management"], "courses": ["B.Sc Nautical Science", "B.Tech Marine Engineering", "MBA Port & Shipping"], "rating": 4.5, "type": "Government", "fee_range": "medium", "annual_fees": "₹1,00,000-2,00,000/year", "scholarship_available": True},
    {"id": "navy_002", "name": "Tolani Maritime Institute", "location": "Pune, Maharashtra", "region": "Western India", "state": "Maharashtra", "stream": "Science", "specialties": ["Nautical Science", "Marine Engineering", "Ship Management"], "courses": ["B.Sc Nautical Science", "B.Tech Marine Engineering", "Ship Management Diploma"], "rating": 4.4, "type": "Private", "fee_range": "high", "annual_fees": "₹2,50,000-4,00,000/year", "scholarship_available": True},

    # ====== AVIATION / PILOT TRAINING ======
    {"id": "avi_001", "name": "Indira Gandhi Rashtriya Uran Akademi (IGRUA)", "location": "Rae Bareli, Uttar Pradesh", "region": "Northern India", "state": "Uttar Pradesh", "stream": "Science", "specialties": ["Commercial Pilot Training", "CPL", "Aviation", "Flight Operations"], "courses": ["CPL (Commercial Pilot License)", "PPL (Private Pilot License)", "Aviation Management"], "rating": 4.6, "type": "Government", "fee_range": "premium", "annual_fees": "₹25,00,000-40,00,000 (Full Course)", "scholarship_available": True},
    {"id": "avi_002", "name": "Rajiv Gandhi National Aviation University", "location": "Raebareli, Uttar Pradesh", "region": "Northern India", "state": "Uttar Pradesh", "stream": "Science", "specialties": ["Aviation Management", "Aerospace Engineering", "Air Traffic Control", "Airport Operations"], "courses": ["B.Tech Aerospace", "BBA Aviation Management", "Diploma Air Traffic Control"], "rating": 4.3, "type": "Government", "fee_range": "medium", "annual_fees": "₹1,50,000-2,50,000/year", "scholarship_available": True},
]


def get_income_fee_ranges(family_income: str) -> list:
    """
    Map family income bracket to affordable fee ranges.
    Returns list of allowable fee_range values.
    """
    fi = family_income.lower()
    if "below 2.5" in fi or "below ₹2.5" in fi or "less than 2.5" in fi or "very low" in fi:
        return ["low"]
    elif "2.5" in fi and ("5" in fi or "lpa" in fi):
        return ["low", "medium"]
    elif "5" in fi and "10" in fi:
        return ["low", "medium", "high"]
    elif "10" in fi and "25" in fi:
        return ["low", "medium", "high", "premium"]
    elif "above 25" in fi or "25+" in fi or "high income" in fi or "very high" in fi:
        return ["low", "medium", "high", "premium"]
    else:
        return ["low", "medium", "high"]  # Default: moderate income


def get_state_from_region_preference(home_region: str, study_preference: str) -> list:
    """
    Return list of allowed states/regions based on home region and study preference.
    study_preference: 'home_state', 'nearby_states', 'anywhere'
    """
    region_state_map = {
        "jammu & kashmir": ["Jammu & Kashmir"],
        "north india": ["Delhi", "Uttar Pradesh", "Haryana", "Punjab", "Uttarakhand", "Himachal Pradesh", "Chandigarh"],
        "west india": ["Maharashtra", "Gujarat", "Rajasthan", "Goa"],
        "south india": ["Tamil Nadu", "Kerala", "Karnataka", "Andhra Pradesh", "Telangana"],
        "east india": ["West Bengal", "Bihar", "Odisha", "Jharkhand"],
        "north-east india": ["Assam", "Meghalaya", "Manipur", "Mizoram", "Nagaland", "Sikkim", "Tripura"],
        "central india": ["Madhya Pradesh", "Chhattisgarh"],
    }

    nearby_map = {
        "jammu & kashmir": ["Jammu & Kashmir", "Himachal Pradesh", "Punjab", "Delhi"],
        "north india": ["Delhi", "Uttar Pradesh", "Haryana", "Punjab", "Uttarakhand", "Himachal Pradesh", "Rajasthan"],
        "west india": ["Maharashtra", "Gujarat", "Rajasthan", "Goa", "Madhya Pradesh"],
        "south india": ["Tamil Nadu", "Kerala", "Karnataka", "Andhra Pradesh", "Telangana"],
        "east india": ["West Bengal", "Bihar", "Odisha", "Jharkhand", "Assam"],
        "north-east india": ["Assam", "West Bengal", "Meghalaya", "Manipur", "Sikkim"],
        "central india": ["Madhya Pradesh", "Chhattisgarh", "Maharashtra", "Uttar Pradesh", "Rajasthan"],
    }

    pref = study_preference.lower()
    home = home_region.lower()

    if "anywhere" in pref or "any state" in pref or "" == home:
        return None  # No filter — all states

    if "home state" in pref or "my state" in pref or "same state" in pref:
        states = region_state_map.get(home, [])
        return states if states else None

    if "nearby" in pref or "neighbouring" in pref or "adjacent" in pref:
        states = nearby_map.get(home, [])
        return states if states else None

    return None  # fallback: no filter


def get_colleges_by_stream(stream: str, region: str = None) -> list:
    """Get colleges filtered by stream and optionally by region"""
    filtered = [c for c in COLLEGES_DATABASE if c["stream"] == stream]
    if region and region not in ("All India", "anywhere"):
        filtered = [c for c in filtered if c["region"] == region]
    return sorted(filtered, key=lambda x: x["rating"], reverse=True)


def get_all_regions() -> list:
    """Get all unique regions in the database"""
    return sorted(set(c["region"] for c in COLLEGES_DATABASE))


def get_colleges_for_recommendation(
    stream: str,
    location_preference: str = "anywhere",
    family_income: str = "",
    home_region: str = "",
    study_preference: str = "anywhere",
) -> list:
    """
    Get college recommendations based on stream, location, and income.
    Returns sorted list of colleges relevant to student's profile.
    """
    # Step 1: Filter by stream
    stream_clean = stream.replace(" Stream", "").strip()
    filtered = [c for c in COLLEGES_DATABASE if c["stream"] == stream_clean]

    # Step 2: Filter by income/affordability
    if family_income:
        affordable_ranges = get_income_fee_ranges(family_income)
        filtered = [c for c in filtered if c.get("fee_range", "medium") in affordable_ranges]

    # Step 3: Filter by location preference
    allowed_states = get_state_from_region_preference(home_region, study_preference)
    if allowed_states:
        state_filtered = [c for c in filtered if c.get("state") in allowed_states]
        # If too few matches, widen to all
        if len(state_filtered) >= 2:
            filtered = state_filtered

    # Legacy location_preference support (hometown = J&K)
    if location_preference == "hometown" and not home_region:
        jk_filtered = [c for c in filtered if c.get("region") == "Jammu & Kashmir"]
        if jk_filtered:
            filtered = jk_filtered

    # Step 4: Sort by rating
    return sorted(filtered, key=lambda x: x["rating"], reverse=True)


# ── Course keyword map ────────────────────────────────────────────────────────
# Maps common course names to search keywords used against a college's course/specialties fields
COURSE_KEYWORDS = {
    # Science / Engineering
    "b.tech cse": ["CSE", "Computer Science", "Software", "IT", "Information Technology"],
    "b.tech ece": ["ECE", "Electronics", "Electrical", "Communication Engineering"],
    "b.tech mechanical": ["Mechanical", "Production", "Manufacturing", "Automotive"],
    "b.tech civil": ["Civil", "Infrastructure", "Construction", "Structural"],
    "b.tech chemical": ["Chemical", "Petrochemical", "Process Engineering"],
    "b.tech aerospace": ["Aerospace", "Aeronautical", "Aviation", "Space"],
    "b.tech biotechnology": ["Biotechnology", "Biotech", "Bioinformatics", "Biochemical"],
    "b.tech marine engineering": ["Marine Engineering", "Ship Technology", "Naval Architecture"],
    "b.sc physics": ["Physics", "Applied Physics", "Engineering Physics"],
    "b.sc chemistry": ["Chemistry", "Applied Chemistry", "Biochemistry"],
    "b.sc mathematics": ["Mathematics", "Statistics", "Actuarial", "Math"],
    "b.sc biology": ["Biology", "Botany", "Zoology", "Life Sciences", "Microbiology"],
    "b.sc computer science": ["Computer Science", "CSE", "IT", "Software"],
    "mbbs": ["MBBS", "Medical", "Medicine", "Clinical"],
    "b.pharma": ["Pharmacy", "Pharma", "Pharmaceutical"],
    # Commerce / Management
    "b.com": ["Commerce", "Accounting", "B.Com", "Financial Accounting"],
    "b.com (hons)": ["Commerce", "B.Com", "Accounting", "Finance"],
    "bba": ["Business Administration", "BBA", "Management", "Business Studies"],
    "ca": ["CA", "Chartered Accountancy", "Accounting", "ICAI", "Commerce"],
    "mba": ["MBA", "Management", "Business Administration"],
    "integrated mba": ["Integrated MBA", "BBA", "Management"],
    "actuarial science": ["Actuarial", "Statistics", "Risk", "Mathematics"],
    # Arts / Law / Social Sciences
    "ba llb": ["Law", "LLB", "Legal", "BA LLB", "Integrated Law"],
    "ba english": ["English", "Literature", "Journalism", "Communication"],
    "ba economics": ["Economics", "Finance", "Economic", "Policy"],
    "ba political science": ["Political Science", "Public Administration", "Civics"],
    "ba psychology": ["Psychology", "Counselling", "Mental Health", "Behavioural"],
    "ba history": ["History", "Heritage", "Archaeology", "Medieval"],
    "ba journalism": ["Journalism", "Mass Communication", "Media Studies", "Visual Communication"],
    "b.design": ["Design", "UI/UX", "Visual Design", "Graphic Design", "Fashion"],
    "b.planning": ["Planning", "Urban Planning", "Architecture", "City Planning"],
    "ba social work": ["Social Work", "MSW", "Community Development"],
    "bfa": ["Fine Arts", "BFA", "Design", "Painting", "Sculpture"],
}


def filter_colleges_by_course(colleges: list, course: str) -> list:
    """
    Filter colleges that offer the given course using keyword matching.
    Tries multiple levels of matching before giving up.
    """
    if not course:
        return colleges

    course_lower = course.lower().strip()

    # 1. Get keywords from the map (exact course name match)
    keywords = []
    for key, kws in COURSE_KEYWORDS.items():
        if key in course_lower or course_lower in key:
            keywords.extend(kws)

    # 2. Also add raw words from the course name itself (e.g. "B.Tech CSE" → ["B.Tech", "CSE"])
    raw_words = [w for w in course.replace(".", " ").split() if len(w) > 2]
    keywords.extend(raw_words)

    # 3. Deduplicate, lowercase for matching
    keywords_lower = list({k.lower() for k in keywords})

    def college_matches(college: dict) -> bool:
        searchable = " ".join([
            " ".join(college.get("courses", [])),
            " ".join(college.get("specialties", [])),
        ]).lower()
        return any(kw in searchable for kw in keywords_lower)

    matched = [c for c in colleges if college_matches(c)]

    # Fallback: return all stream colleges sorted by rating if no course match
    return matched if matched else []


if __name__ == "__main__":
    print("College Database Summary")
    print(f"Total Colleges: {len(COLLEGES_DATABASE)}")
    print(f"Regions: {len(get_all_regions())}")
    for stream_name in ["Science", "Commerce", "Arts"]:
        count = len([c for c in COLLEGES_DATABASE if c["stream"] == stream_name])
        print(f"  {stream_name}: {count} colleges")
