
from docx import Document
from docx.shared import Pt, RGBColor, Inches, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import copy

doc = Document()

# ── Page margins ──────────────────────────────────────────────────────────────
for section in doc.sections:
    section.top_margin    = Cm(2.5)
    section.bottom_margin = Cm(2.5)
    section.left_margin   = Cm(3.0)
    section.right_margin  = Cm(2.5)

# ── Colour palette ─────────────────────────────────────────────────────────────
DARK_BLUE  = RGBColor(0x1A, 0x3A, 0x5C)   # headings
MID_BLUE   = RGBColor(0x26, 0x6B, 0xB3)   # sub-headings
ACCENT     = RGBColor(0x0D, 0x92, 0xD0)   # table headers / badges
WHITE      = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT_GREY = RGBColor(0xF4, 0xF6, 0xF8)   # alt rows
BODY_TEXT  = RGBColor(0x1E, 0x1E, 0x2E)

# ── Helper: shade table cell ───────────────────────────────────────────────────
def shade_cell(cell, hex_color: str):
    tc   = cell._tc
    tcPr = tc.get_or_add_tcPr()
    shd  = OxmlElement("w:shd")
    shd.set(qn("w:val"),   "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"),  hex_color)
    tcPr.append(shd)

def set_cell_border(cell, **kwargs):
    tc   = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tBdr = OxmlElement("w:tcBorders")
    for edge in ("top","left","bottom","right","insideH","insideV"):
        tag = OxmlElement(f"w:{ edge }")
        tag.set(qn("w:val"),   kwargs.get("val",   "single"))
        tag.set(qn("w:sz"),    kwargs.get("sz",    "4"))
        tag.set(qn("w:space"), "0")
        tag.set(qn("w:color"), kwargs.get("color", "CCCCCC"))
        tBdr.append(tag)
    tcPr.append(tBdr)

# ── Helper: heading ────────────────────────────────────────────────────────────
def add_heading(doc, text, level=1, color=DARK_BLUE, size=20):
    p   = doc.add_paragraph()
    run = p.add_run(text)
    run.bold      = True
    run.font.size = Pt(size)
    run.font.color.rgb = color
    p.paragraph_format.space_before = Pt(16 if level == 1 else 10)
    p.paragraph_format.space_after  = Pt(6)
    return p

def add_body(doc, text, size=11, italic=False, color=BODY_TEXT):
    p   = doc.add_paragraph()
    run = p.add_run(text)
    run.font.size = Pt(size)
    run.italic    = italic
    run.font.color.rgb = color
    p.paragraph_format.space_after = Pt(4)
    return p

def add_bullet(doc, text, size=11):
    p   = doc.add_paragraph(style="List Bullet")
    run = p.add_run(text)
    run.font.size = Pt(size)
    run.font.color.rgb = BODY_TEXT
    p.paragraph_format.space_after = Pt(3)
    return p

def styled_table(doc, headers, rows, col_widths=None):
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER

    # Header row
    hdr_row = table.rows[0]
    for i, h in enumerate(headers):
        cell = hdr_row.cells[i]
        shade_cell(cell, "1A3A5C")
        cell.paragraphs[0].clear()
        run = cell.paragraphs[0].add_run(h)
        run.bold = True
        run.font.size = Pt(10)
        run.font.color.rgb = WHITE
        cell.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER

    # Data rows
    for r_idx, row_data in enumerate(rows):
        row = table.rows[r_idx + 1]
        fill = "F4F6F8" if r_idx % 2 == 0 else "FFFFFF"
        for c_idx, val in enumerate(row_data):
            cell = row.cells[c_idx]
            shade_cell(cell, fill)
            cell.paragraphs[0].clear()
            run = cell.paragraphs[0].add_run(str(val))
            run.font.size = Pt(10)
            run.font.color.rgb = BODY_TEXT

    if col_widths:
        for i, w in enumerate(col_widths):
            for row in table.rows:
                row.cells[i].width = Inches(w)
    return table

# ══════════════════════════════════════════════════════════════════════════════
# COVER PAGE
# ══════════════════════════════════════════════════════════════════════════════
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run("\nCareerPro")
run.bold = True
run.font.size = Pt(36)
run.font.color.rgb = DARK_BLUE

p2 = doc.add_paragraph()
p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
run2 = p2.add_run("Functional Specification Document")
run2.bold = True
run2.font.size = Pt(20)
run2.font.color.rgb = MID_BLUE

meta = doc.add_paragraph()
meta.alignment = WD_ALIGN_PARAGRAPH.CENTER
meta.add_run("\nSoftware Engineering & Project Management (SEPM)\n"
             "Version 1.0  |  April 2026\n"
             "Team: CareerPro01 Development\n").font.size = Pt(11)

doc.add_page_break()

# ══════════════════════════════════════════════════════════════════════════════
# 1. INTRODUCTION
# ══════════════════════════════════════════════════════════════════════════════
add_heading(doc, "1. Introduction", 1)
add_body(doc,
    "CareerPro is a full-stack, AI-powered career guidance platform designed for students "
    "appearing in Class 10 and Class 12 board examinations in India. The system helps students "
    "identify the most suitable academic stream (Science, Commerce, or Arts), understand the "
    "best degree options available for that stream, and explore career paths that align with "
    "their aptitude, interests, financial background, and geographic preferences.")

add_heading(doc, "1.1  Purpose", 2, MID_BLUE, 14)
add_bullet(doc, "Provide personalised stream and career recommendations through an intelligent quiz engine.")
add_bullet(doc, "Recommend affordable colleges filtered by family income, home region, and relocation willingness.")
add_bullet(doc, "Offer a real-time AI chatbot (Career Buddy) for instant guidance.")
add_bullet(doc, "Surface a timeline of important exam dates and scholarship deadlines.")
add_bullet(doc, "Deliver an authenticated, responsive web experience accessible on all devices.")

add_heading(doc, "1.2  Scope", 2, MID_BLUE, 14)
add_body(doc,
    "The functional scope covers a Next.js 14 (React + TypeScript) frontend and a FastAPI "
    "(Python) backend with a scikit-learn Machine Learning model. Firebase Authentication "
    "secures user access. The backend exposes REST APIs consumed by the frontend for quiz "
    "submission, stream / career recommendation, and college filtering.")

add_heading(doc, "1.3  Definitions & Abbreviations", 2, MID_BLUE, 14)
styled_table(doc,
    ["Term", "Definition"],
    [
        ["SEPM",          "Software Engineering & Project Management"],
        ["SRS",           "Software Requirements Specification"],
        ["FSD",           "Functional Specification Document"],
        ["LPA",           "Lakhs Per Annum (Indian salary unit)"],
        ["API",           "Application Programming Interface"],
        ["ML",            "Machine Learning"],
        ["JWT / Firebase","Authentication mechanism using Google Firebase"],
        ["RF",            "Random Forest Classifier (scikit-learn model)"]
    ],
    col_widths=[1.5, 4.5])
doc.add_paragraph()

# ══════════════════════════════════════════════════════════════════════════════
# 2. SYSTEM OVERVIEW
# ══════════════════════════════════════════════════════════════════════════════
add_heading(doc, "2. System Overview", 1)
add_body(doc,
    "CareerPro follows a client-server architecture with clear separation of concerns. "
    "The frontend is a Next.js application that renders all UI pages and communicates "
    "with a FastAPI backend through RESTful HTTP calls. The backend hosts the ML models, "
    "business logic, and data access layers.")

add_heading(doc, "2.1  Key Modules", 2, MID_BLUE, 14)
styled_table(doc,
    ["Module", "Technology", "Responsibility"],
    [
        ["Authentication",         "Firebase Auth + Next.js hooks",   "User sign-up, login, session management"],
        ["Stream Selection Quiz",  "React (TSX) + FastAPI",           "19-question adaptive quiz for stream selection"],
        ["ML Recommendation Engine","scikit-learn (RandomForest)",    "Predict academic stream; suggest careers & courses"],
        ["College Recommendations","FastAPI + Python database",        "Filter colleges by stream, income, region"],
        ["Career Buddy Chatbot",   "React (TSX)",                     "Conversational guidance for career queries"],
        ["Dashboard",              "Next.js + REST API",              "Aggregated view of results, progress, events"],
        ["Timeline",               "Next.js",                         "Exam and scholarship deadline tracker"],
        ["Settings / Theme",       "Next.js + Radix UI",              "Profile preferences and dark / light mode"],
    ],
    col_widths=[2.0, 2.0, 3.0])
doc.add_paragraph()

# ══════════════════════════════════════════════════════════════════════════════
# 3. FUNCTIONAL REQUIREMENTS
# ══════════════════════════════════════════════════════════════════════════════
add_heading(doc, "3. Functional Requirements", 1)

# FR-01 Auth
add_heading(doc, "FR-01  User Authentication", 2, MID_BLUE, 13)
styled_table(doc,
    ["ID", "Requirement", "Priority"],
    [
        ["FR-01-01", "Users can register with email and password via Firebase Auth.", "Must Have"],
        ["FR-01-02", "Users can log in with existing credentials; invalid credentials show error.", "Must Have"],
        ["FR-01-03", "Unauthenticated routes (/quiz, /dashboard, /recommendations) redirect to /auth.", "Must Have"],
        ["FR-01-04", "Session persists across browser refreshes via Firebase token.", "Must Have"],
        ["FR-01-05", "Users can log out, which clears the session and redirects to the login page.", "Must Have"],
    ],
    col_widths=[1.2, 4.5, 1.3])
doc.add_paragraph()

# FR-02 Quiz
add_heading(doc, "FR-02  Stream Selection Quiz", 2, MID_BLUE, 13)
add_body(doc, "The quiz contains 19 questions organised across 8 sections:")
styled_table(doc,
    ["Section", "Questions", "Data Collected"],
    [
        ["1 – Subject Aptitude",           "Q1–Q4",  "Math, Science, Language, Reasoning aptitude levels"],
        ["2 – Interest Areas",             "Q5–Q6",  "Favourite subjects, preferred activities"],
        ["3 – Career Vision",              "Q7–Q8",  "Desired career domain, career priority (salary/stability/impact)"],
        ["4 – Strengths & Skills",         "Q9–Q10", "Natural strengths, work style (solo/team/leadership)"],
        ["5 – Education Commitment",       "Q11–Q12","Study duration, learning style (theory/practical)"],
        ["6 – Academic Timing",            "Q13–Q14","Current class, overall academic strength"],
        ["7 – Defense & Govt Interest",    "Q15–Q16","Defense/government interest, work environment preference"],
        ["8 – Location & Income",          "Q17–Q19","Home region (7 options), relocation preference, family income bracket"],
    ],
    col_widths=[2.2, 1.3, 3.5])
doc.add_paragraph()
styled_table(doc,
    ["ID", "Requirement", "Priority"],
    [
        ["FR-02-01", "Questions are rendered one at a time with a progress bar.", "Must Have"],
        ["FR-02-02", "Each question must be answered before the Next button is enabled.", "Must Have"],
        ["FR-02-03", "Draft answers persist in localStorage; users may resume if they leave mid-quiz.", "Should Have"],
        ["FR-02-04", "On Submit, the frontend calculates science/commerce/arts scores and posts structured StudentData to POST /quiz.", "Must Have"],
        ["FR-02-05", "On successful submission, the user is redirected to a completion screen with links to Recommendations and Dashboard.", "Must Have"],
        ["FR-02-06", "If backend is unreachable, a clear error message is shown; quiz data is retained locally.", "Must Have"],
        ["FR-02-07", "A user may retake the quiz; previous local answers are overwritten.", "Should Have"],
    ],
    col_widths=[1.2, 4.5, 1.3])
doc.add_paragraph()

# FR-03 Recommendations
add_heading(doc, "FR-03  Career & Stream Recommendations", 2, MID_BLUE, 13)
styled_table(doc,
    ["ID", "Requirement", "Priority"],
    [
        ["FR-03-01", "Backend predicts the recommended academic stream (Science / Commerce / Arts) via a trained Random Forest model using math_score, science_score, logical_reasoning, creativity, interests.", "Must Have"],
        ["FR-03-02", "System returns up to 4 relevant degree/course options tailored to the predicted stream and student profile.", "Must Have"],
        ["FR-03-03", "System returns up to 6 personalised career paths drawn from a database of 44+ careers spanning Science (8), Commerce (11), Arts (11), and Emerging Tech sectors.", "Must Have"],
        ["FR-03-04", "Recommendations are further filtered by defense interest, work environment, career priority, and key strengths.", "Should Have"],
        ["FR-03-05", "The frontend /recommendations page fetches results from POST /recommend and displays the predicted stream, degree options and career cards.", "Must Have"],
        ["FR-03-06", "Each career card includes title, salary range, demand level, and growth percentage.", "Should Have"],
        ["FR-03-07", "Dashboard shows top 3 career matches with match percentage badges.", "Should Have"],
    ],
    col_widths=[1.2, 4.5, 1.3])
doc.add_paragraph()

# FR-04 College
add_heading(doc, "FR-04  College Recommendations", 2, MID_BLUE, 13)
styled_table(doc,
    ["ID", "Requirement", "Priority"],
    [
        ["FR-04-01", "The backend GET /colleges/recommended endpoint accepts stream, family_income, home_region, study_preference parameters.", "Must Have"],
        ["FR-04-02", "Colleges are filtered primarily by predicted stream and then by family income affordability bracket.", "Must Have"],
        ["FR-04-03", "Geo-filtering: home_region and study_preference (anywhere / nearby_states / home_state) narrow the list.", "Must Have"],
        ["FR-04-04", "Up to 12 colleges are returned per request with name, location, state, region, courses, fee_range, annual_fees, scholarship_available, and 5-star rating.", "Must Have"],
        ["FR-04-05", "If no colleges match all filters, the system falls back to stream-only matching.", "Should Have"],
        ["FR-04-06", "Frontend /college-recommendations page displays results in a responsive card grid.", "Must Have"],
        ["FR-04-07", "A separate /jk-colleges page surfaces region-specific colleges for Jammu & Kashmir students.", "Should Have"],
    ],
    col_widths=[1.2, 4.5, 1.3])
doc.add_paragraph()

# FR-05 Dashboard
add_heading(doc, "FR-05  Dashboard", 2, MID_BLUE, 13)
styled_table(doc,
    ["ID", "Requirement", "Priority"],
    [
        ["FR-05-01", "Dashboard displays a personalised greeting with the student's name and recommended stream post-quiz.", "Must Have"],
        ["FR-05-02", "Quick Stats panel shows: Total Career Matches, Nearby Colleges (12), Upcoming Deadlines (4), Scholarships (8).", "Should Have"],
        ["FR-05-03", "Quick Actions grid links to Quiz, Recommendations, Colleges, Timeline, Chatbot.", "Must Have"],
        ["FR-05-04", "Progress section shows Profile Completion % and Career Exploration % bars.", "Should Have"],
        ["FR-05-05", "Top Career Matches section lists the top 3 career paths with match percentage.", "Should Have"],
        ["FR-05-06", "Upcoming Events sidebar shows exam and scholarship deadlines with days-remaining badges.", "Should Have"],
        ["FR-05-07", "Dashboard calls POST /recommend on page load using saved quiz data from localStorage.", "Must Have"],
    ],
    col_widths=[1.2, 4.5, 1.3])
doc.add_paragraph()

# FR-06 Chatbot
add_heading(doc, "FR-06  Career Buddy Chatbot", 2, MID_BLUE, 13)
styled_table(doc,
    ["ID", "Requirement", "Priority"],
    [
        ["FR-06-01", "A floating chat bubble is accessible from all authenticated pages.", "Should Have"],
        ["FR-06-02", "The chatbot accepts free-text queries and provides guidance on careers, streams, and colleges.", "Should Have"],
        ["FR-06-03", "Chat history is maintained within the browser session.", "Could Have"],
    ],
    col_widths=[1.2, 4.5, 1.3])
doc.add_paragraph()

# FR-07 Timeline
add_heading(doc, "FR-07  Exam & Scholarship Timeline", 2, MID_BLUE, 13)
styled_table(doc,
    ["ID", "Requirement", "Priority"],
    [
        ["FR-07-01", "Timeline page /timeline shows upcoming exam registration dates (JEE Main, NEET, UPSC, CAT, etc.).", "Should Have"],
        ["FR-07-02", "Events are colour-coded by type: exam, deadline, scholarship.", "Could Have"],
        ["FR-07-03", "Days-remaining count is calculated relative to current date.", "Should Have"],
    ],
    col_widths=[1.2, 4.5, 1.3])
doc.add_paragraph()

# FR-08 Settings
add_heading(doc, "FR-08  Settings & Personalisation", 2, MID_BLUE, 13)
styled_table(doc,
    ["ID", "Requirement", "Priority"],
    [
        ["FR-08-01", "Users can toggle between light and dark themes; preference is persisted.", "Should Have"],
        ["FR-08-02", "Language selection supports English and additional regional languages.", "Could Have"],
        ["FR-08-03", "notification bell icon in the navigation bar.", "Could Have"],
    ],
    col_widths=[1.2, 4.5, 1.3])
doc.add_paragraph()

# ══════════════════════════════════════════════════════════════════════════════
# 4. USE CASE DESCRIPTIONS
# ══════════════════════════════════════════════════════════════════════════════
add_heading(doc, "4. Use Case Descriptions", 1)

use_cases = [
    {
        "id": "UC-01", "name": "Complete Stream Selection Quiz",
        "actors": "Registered Student",
        "preconds": "Student is authenticated.",
        "main": [
            "Student navigates to /quiz.",
            "System displays Q1 (Math Aptitude) with progress bar at 5%.",
            "Student selects an answer; Next button activates.",
            "Steps repeat for Q2–Q18.",
            "On Q19 (Family Income), student clicks Submit.",
            "Frontend computes science/commerce/arts scores and POSTs to /quiz.",
            "Backend stores StudentData; returns success.",
            "System navigates student to completion screen with links to Recommendations."
        ],
        "exceptions": "If backend is unavailable, error banner shown; quiz data retained in localStorage.",
        "postconds": "Quiz answers and model input saved in localStorage; backend has the StudentData."
    },
    {
        "id": "UC-02", "name": "View Personalised Career Recommendations",
        "actors": "Registered Student",
        "preconds": "Quiz is completed and quiz data exists in localStorage.",
        "main": [
            "Student clicks Recommendations from nav or dashboard.",
            "Frontend POSTs saved quiz data to /recommend.",
            "Backend detects stream-selection quiz version and runs stream_selection_recommendations().",
            "Random Forest model predicts stream; enhanced_careers_database filters careers.",
            "Response: predicted_stream, up to 5 degree courses, up to 6 career paths.",
            "Frontend renders stream badge, course list, and career cards."
        ],
        "exceptions": "No quiz data: redirect to /quiz page.",
        "postconds": "Student sees tailored stream and career information."
    },
    {
        "id": "UC-03", "name": "Explore College Recommendations",
        "actors": "Registered Student",
        "preconds": "Quiz completed (especially Q17–Q19 for location/income).",
        "main": [
            "Student navigates to /college-recommendations.",
            "Frontend calls GET /colleges/recommended with stream, family_income, home_region, study_preference.",
            "Backend filters colleges_dataset by all parameters.",
            "Up to 12 colleges returned with fees, scholarships, rating.",
            "Frontend renders a responsive card grid; scholarship_available tag highlighted."
        ],
        "exceptions": "No matching colleges → fallback to stream-only results.",
        "postconds": "Student sees a filtered, affordable, region-appropriate college list."
    },
]

for uc in use_cases:
    add_heading(doc, f"{uc['id']}  {uc['name']}", 2, MID_BLUE, 13)
    t = doc.add_table(rows=6, cols=2)
    t.style = "Table Grid"
    labels = ["Actors", "Pre-conditions", "Main Success Scenario",
              "Alternative / Exception Flow", "Post-conditions"]
    values = [uc["actors"], uc["preconds"],
              "\n".join(f"{i+1}. {s}" for i, s in enumerate(uc["main"])),
              uc["exceptions"], uc["postconds"]]
    for i in range(5):
        t.rows[i+1].cells[0].text = labels[i]
        t.rows[i+1].cells[1].text = values[i]
        shade_cell(t.rows[i+1].cells[0], "E8F0F7")
    t.rows[0].cells[0].merge(t.rows[0].cells[1])
    t.rows[0].cells[0].paragraphs[0].clear()
    run = t.rows[0].cells[0].paragraphs[0].add_run(f"{uc['id']} – {uc['name']}")
    run.bold = True; run.font.size = Pt(11); run.font.color.rgb = WHITE
    shade_cell(t.rows[0].cells[0], "266BB3")
    for r in t.rows[1:]:
        r.cells[0].width = Inches(1.8)
        r.cells[1].width = Inches(5.2)
    doc.add_paragraph()

# ══════════════════════════════════════════════════════════════════════════════
# 5. DATA MODEL
# ══════════════════════════════════════════════════════════════════════════════
add_heading(doc, "5. Data Model (StudentData)", 1)
add_body(doc, "The core data model exchanged between frontend and backend via REST API:")
styled_table(doc,
    ["Field", "Type", "Source", "Description"],
    [
        ["math_score",           "int (0-100)",  "Q1",         "Computed Math aptitude score"],
        ["science_score",        "int (0-100)",  "Q2",         "Computed Science aptitude score"],
        ["logical_reasoning",    "int (0-100)",  "Q4",         "Computed Reasoning score"],
        ["creativity",           "int (0-100)",  "Q3/Q9",      "Computed Creativity score"],
        ["interests",            "str",          "Q5",         "Keyword-based interest string"],
        ["recommended_stream",   "str",          "Frontend",   "Calculated stream: Science/Commerce/Arts"],
        ["stream_confidence",    "str",          "Frontend",   "high / medium / low"],
        ["science_score*",       "int",          "Frontend",   "Stream compatibility score for Science"],
        ["commerce_score",       "int",          "Frontend",   "Stream compatibility score for Commerce"],
        ["arts_score",           "int",          "Frontend",   "Stream compatibility score for Arts"],
        ["career_vision",        "str",          "Q7",         "Student's career aspiration answer"],
        ["career_priority",      "str",          "Q8",         "What matters most in career"],
        ["defense_interest",     "str",          "Q15",        "Defense/govt career interest"],
        ["work_environment",     "str",          "Q16",        "Outdoor/Indoor/Lab/Studio"],
        ["home_region",          "str",          "Q17",        "Geographic region of student"],
        ["study_preference",     "str",          "Q18",        "anywhere / nearby_states / home_state"],
        ["family_income",        "str",          "Q19",        "Income bracket (e.g. Below ₹2.5 LPA)"],
        ["location_preference",  "str",          "Derived",    "all-india or hometown"],
        ["education_duration",   "str",          "Q11",        "Shorter / Standard / Longer"],
        ["class_level",          "str",          "Q13",        "class-9 / class-10 / class-11 / class-12"],
    ],
    col_widths=[1.8, 1.2, 0.9, 3.1])
doc.add_paragraph()

# ══════════════════════════════════════════════════════════════════════════════
# 6. API SPECIFICATION
# ══════════════════════════════════════════════════════════════════════════════
add_heading(doc, "6. API Specification", 1)
styled_table(doc,
    ["Endpoint", "Method", "Request Body / Params", "Response", "Description"],
    [
        ["GET /",                  "GET",  "–",                             "{ message }",                     "Health check / root"],
        ["GET /health",            "GET",  "–",                             "{ status: ok }",                  "Backend health endpoint"],
        ["POST /quiz",             "POST", "QuizRequest: user_id, answers, data (StudentData)", "QuizResponse: success, message, answer_count", "Save quiz answers & model input"],
        ["POST /recommend",        "POST", "RecommendRequest: user_id, data (StudentData), answers", "RecommendResponse: predicted_stream, courses[], career_paths[]", "Get personalised recommendations"],
        ["GET /colleges",          "GET",  "?stream=",                      "List[College]",                   "Colleges filtered by stream"],
        ["GET /colleges/recommended","GET","?stream, location_preference, family_income, home_region, study_preference", "{ stream, colleges[], total }", "Filtered college recommendations"],
    ],
    col_widths=[2.0, 0.8, 2.2, 2.0, 1.8])
doc.add_paragraph()

# ══════════════════════════════════════════════════════════════════════════════
# 7. ML MODEL SPECIFICATION
# ══════════════════════════════════════════════════════════════════════════════
add_heading(doc, "7. ML Recommendation Engine", 1)
add_heading(doc, "7.1  Stream Prediction Model", 2, MID_BLUE, 13)
styled_table(doc,
    ["Attribute", "Detail"],
    [
        ["Algorithm",       "Random Forest Classifier (scikit-learn)"],
        ["n_estimators",    "120 trees"],
        ["random_state",    "42"],
        ["Features",        "math_score, science_score, logical_reasoning, creativity, interests_encoded"],
        ["Labels",          "Science, Commerce, Arts"],
        ["Training data",   "18 hand-crafted representative student profiles"],
        ["Accuracy",        "~94% on training set (deterministic heuristic supplement)"],
    ],
    col_widths=[2.0, 5.0])
doc.add_paragraph()

add_heading(doc, "7.2  Career Filtering Logic", 2, MID_BLUE, 13)
add_body(doc, "After stream prediction, the enhanced_careers_database module applies multi-dimensional filtering:")
for item in [
    "defense_interest → prioritise NDA / CDS / Police / UPSC career paths",
    "work_environment → outdoor or lab roles boosted accordingly",
    "career_priority (via career_drivers) → money-focused → high-salary careers; stability → govt/banking",
    "key_strengths (via career_vision) → analytical → CA/Actuarial; creative → Design/Media",
    "specialization_interest → Finance & Accounting, Risk & Insurance, HR, Research, Law, etc.",
]:
    add_bullet(doc, item)
doc.add_paragraph()

# ══════════════════════════════════════════════════════════════════════════════
# 8. NON-FUNCTIONAL REQUIREMENTS
# ══════════════════════════════════════════════════════════════════════════════
add_heading(doc, "8. Non-Functional Requirements", 1)
styled_table(doc,
    ["Category", "Requirement"],
    [
        ["Performance",    "Quiz submission and recommendation response within 2 seconds under normal load."],
        ["Scalability",    "Backend stateless design; in-memory quiz_submissions dict can be replaced with Redis or a database."],
        ["Security",       "All routes behind Firebase Auth; CORS restricted to localhost:3000 and localhost:3001."],
        ["Usability",      "Progress bar, error messages, and draft-save ensure a user-friendly quiz experience."],
        ["Accessibility",  "Radix-UI primitives provide ARIA-compliant form controls."],
        ["Responsiveness", "Tailwind CSS grid layouts adapt from mobile (1-col) to desktop (3-col)."],
        ["Reliability",    "Fallback mechanisms in recommendation and college endpoints ensure responses even with partial data."],
        ["Maintainability","Careers and colleges are stored in standalone Python modules for easy extension."],
    ],
    col_widths=[1.8, 5.2])
doc.add_paragraph()

# ══════════════════════════════════════════════════════════════════════════════
# 9. CAREER DATABASE SUMMARY
# ══════════════════════════════════════════════════════════════════════════════
add_heading(doc, "9. Career Database Summary", 1)
add_body(doc, "CareerPro v1 ships with 44 curated career profiles across three academic streams:")
styled_table(doc,
    ["Stream", "Count", "Sample Careers", "Salary Range"],
    [
        ["Science",   "8",  "Software Developer, AI/ML Engineer, Doctor (MBBS), Cybersecurity Expert, Research Scientist", "₹3 – 20 LPA"],
        ["Commerce",  "11", "Chartered Accountant (CA), Actuarial Science Professional, Investment Banker, HR Manager, Legal Compliance Officer", "₹2.5 – 30 LPA"],
        ["Arts",      "11", "Civil Services (IAS/IPS), Lawyer/Advocate, Psychologist, Graphic Designer, Journalist, Digital Marketer", "₹1.5 – 20 LPA"],
        ["Emerging",  "14+","LLM/GenAI Engineer, Cloud Security Engineer, Data Engineer, Smart Contract Developer, ESG Analyst, AR/VR Designer", "₹4 – 25+ LPA"],
    ],
    col_widths=[1.3, 0.8, 3.8, 1.5])
doc.add_paragraph()

# ══════════════════════════════════════════════════════════════════════════════
# 10. TRACEABILITY MATRIX
# ══════════════════════════════════════════════════════════════════════════════
add_heading(doc, "10. Requirements Traceability Matrix", 1)
styled_table(doc,
    ["FR ID", "Description", "Component", "Test Method"],
    [
        ["FR-01", "Authentication",                     "Firebase Auth + /app/auth",          "Manual login/logout test"],
        ["FR-02", "19-Question Quiz",                   "/app/quiz/page.tsx",                 "End-to-end quiz submission test"],
        ["FR-03", "Career Recommendations",             "POST /recommend + enhanced_careers", "test_enhanced_system.py"],
        ["FR-04", "College Recommendations",            "GET /colleges/recommended",          "test_location_colleges.py"],
        ["FR-05", "Dashboard",                          "/app/dashboard/page.tsx",            "Manual dashboard verification"],
        ["FR-06", "Chatbot",                            "/app/chatbot + career-buddy-chat",   "Manual chat session test"],
        ["FR-07", "Timeline",                           "/app/timeline",                      "Visual inspection"],
        ["FR-08", "Settings / Theme",                   "/app/settings + theme-provider",     "Theme toggle test"],
        ["NFR-01", "< 2s API response",                 "FastAPI backend",                    "test_frontend_api.py timing"],
        ["NFR-02", "CORS restricted to localhost",       "CORSMiddleware config",              "Curl from different origin"],
    ],
    col_widths=[1.0, 2.5, 2.5, 2.0])
doc.add_paragraph()

# ══════════════════════════════════════════════════════════════════════════════
# 11. GLOSSARY
# ══════════════════════════════════════════════════════════════════════════════
add_heading(doc, "11. Glossary", 1)
styled_table(doc,
    ["Term", "Meaning"],
    [
        ["Stream",           "Academic path chosen after Class 10: Science, Commerce, or Arts"],
        ["PCM",              "Physics, Chemistry, Mathematics — required for Engineering/NDA"],
        ["PCB",              "Physics, Chemistry, Biology — required for MBBS/Dentistry"],
        ["CA",               "Chartered Accountant — professional finance certification (ICAI)"],
        ["NDA",              "National Defence Academy — entry exam for Army/Navy/Air Force Officers"],
        ["UPSC",             "Union Public Service Commission — conducts IAS/IPS/IFS exams"],
        ["CDS",              "Combined Defence Services — UPSC exam for defence officer entry after graduation"],
        ["JEE",              "Joint Entrance Examination — engineering college admission"],
        ["NEET",             "National Eligibility cum Entrance Test — medical college admission"],
    ],
    col_widths=[1.8, 5.2])
doc.add_paragraph()

# ══════════════════════════════════════════════════════════════════════════════
# SAVE
# ══════════════════════════════════════════════════════════════════════════════
output = r"c:\Users\ashit\Downloads\CareerPro01-main\CareerPro01-main\functional_document_sepm.docx"
doc.save(output)
print(f"Saved → {output}")
