
from docx import Document
from docx.shared import Pt, RGBColor, Inches, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document()

# ── Page margins ──────────────────────────────────────────────────────────────
for section in doc.sections:
    section.top_margin    = Cm(2.5)
    section.bottom_margin = Cm(2.5)
    section.left_margin   = Cm(3.0)
    section.right_margin  = Cm(2.5)

# ── Colour palette ─────────────────────────────────────────────────────────────
DARK_BLUE   = RGBColor(0x1A, 0x3A, 0x5C)
MID_BLUE    = RGBColor(0x26, 0x6B, 0xB3)
TEAL        = RGBColor(0x0D, 0x7E, 0x83)
WHITE       = RGBColor(0xFF, 0xFF, 0xFF)
BODY_TEXT   = RGBColor(0x1E, 0x1E, 0x2E)
LIGHT_GREY  = RGBColor(0xF4, 0xF6, 0xF8)

# ── Helpers ───────────────────────────────────────────────────────────────────
def shade_cell(cell, hex_color: str):
    tc   = cell._tc
    tcPr = tc.get_or_add_tcPr()
    shd  = OxmlElement("w:shd")
    shd.set(qn("w:val"),  "clear")
    shd.set(qn("w:color"),"auto")
    shd.set(qn("w:fill"), hex_color)
    tcPr.append(shd)

def add_heading(doc, text, level=1, color=DARK_BLUE, size=20):
    p   = doc.add_paragraph()
    run = p.add_run(text)
    run.bold = True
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

    hdr_row = table.rows[0]
    for i, h in enumerate(headers):
        cell = hdr_row.cells[i]
        shade_cell(cell, "1A3A5C")
        cell.paragraphs[0].clear()
        run = cell.paragraphs[0].add_run(h)
        run.bold = True; run.font.size = Pt(10)
        run.font.color.rgb = WHITE
        cell.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER

    for r_idx, row_data in enumerate(rows):
        row  = table.rows[r_idx + 1]
        fill = "F4F6F8" if r_idx % 2 == 0 else "FFFFFF"
        for c_idx, val in enumerate(row_data):
            cell = row.cells[c_idx]
            shade_cell(cell, fill)
            cell.paragraphs[0].clear()
            run = cell.paragraphs[0].add_run(str(val))
            run.font.size = Pt(10); run.font.color.rgb = BODY_TEXT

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
run.bold = True; run.font.size = Pt(36); run.font.color.rgb = DARK_BLUE

p2 = doc.add_paragraph()
p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
run2 = p2.add_run("Software Architecture Document")
run2.bold = True; run2.font.size = Pt(20); run2.font.color.rgb = MID_BLUE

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
    "This document describes the software architecture of CareerPro – an AI-powered career "
    "guidance platform for Indian high-school students. It captures the system's component "
    "structure, technology choices, data flow, deployment topology, and key architectural "
    "decisions made by the CareerPro01 development team.")

add_heading(doc, "1.1  Purpose", 2, MID_BLUE, 14)
add_body(doc,
    "The Architecture Document serves as the primary reference for developers, reviewers, and "
    "SEPM evaluators to understand how CareerPro is built, why specific technology choices "
    "were made, and how components interact at runtime.")

add_heading(doc, "1.2  Scope", 2, MID_BLUE, 14)
add_bullet(doc, "Frontend: Next.js 14 Single-Page Application (SPA) with App Router.")
add_bullet(doc, "Backend: Python FastAPI REST API with scikit-learn ML model.")
add_bullet(doc, "Authentication: Firebase Authentication (Google Identity Platform).")
add_bullet(doc, "Data Storage: In-memory (demo); Python module-based career and college databases.")
add_bullet(doc, "Styling: Tailwind CSS + Radix UI component library.")
add_body(doc, "Out of scope: production databases, CI/CD pipelines, cloud deployment configuration.")

# ══════════════════════════════════════════════════════════════════════════════
# 2. ARCHITECTURAL STYLE
# ══════════════════════════════════════════════════════════════════════════════
add_heading(doc, "2. Architectural Style", 1)
add_body(doc,
    "CareerPro uses a Layered + Client-Server architecture with a clear separation between "
    "presentation, application logic, and data layers. API communication follows the REST "
    "architectural style (stateless, uniform interface, resource-oriented).")

styled_table(doc,
    ["Principle", "How CareerPro Applies It"],
    [
        ["Separation of Concerns", "Frontend handles UI state; backend holds business/ML logic; Firebase handles identity."],
        ["Stateless API",          "Each HTTP request to FastAPI is self-contained; no server-side session state."],
        ["Single Responsibility",  "careers DB, colleges DB, stream DB are isolated Python modules, each independently updatable."],
        ["Fail-Safe Defaults",     "Fallback functions return generic results if personalised data is insufficient."],
        ["DRY",                    "getBackendUrl() utility centralises backend URL resolution across all frontend pages."],
    ],
    col_widths=[2.2, 4.8])
doc.add_paragraph()

# ══════════════════════════════════════════════════════════════════════════════
# 3. HIGH-LEVEL ARCHITECTURE
# ══════════════════════════════════════════════════════════════════════════════
add_heading(doc, "3. High-Level Architecture", 1)
add_body(doc,
    "The system has three primary external-facing tiers and one internal data layer:")

styled_table(doc,
    ["Tier", "Technology", "Port", "Role"],
    [
        ["Client (Browser)",         "Next.js 14 (React + TypeScript)",  "3000 / 3001",  "Renders UI, manages local state, calls backend APIs"],
        ["API Server (Backend)",     "Python FastAPI + Uvicorn",          "8000",         "Business logic, ML inference, data queries"],
        ["Identity Provider",        "Google Firebase Authentication",   "External HTTPS","Token-based user authentication"],
        ["Data Layer (In-Memory)",   "Python dict + .py module databases","–",            "Stores quiz submissions; accesses career/college data"],
    ],
    col_widths=[2.0, 2.5, 1.2, 3.3])
doc.add_paragraph()

add_body(doc,
    "Flow: Browser → Next.js (renders page) → FastAPI (REST calls) → Python Data Modules → Response back to Browser. "
    "Authentication token (Firebase JWT) is validated by the Next.js hooks; the backend currently trusts user_id passed in request body.",
    italic=True)

# ══════════════════════════════════════════════════════════════════════════════
# 4. COMPONENT ARCHITECTURE
# ══════════════════════════════════════════════════════════════════════════════
add_heading(doc, "4. Component Architecture", 1)

add_heading(doc, "4.1  Frontend Components", 2, MID_BLUE, 13)
styled_table(doc,
    ["Component / File", "Path", "Responsibility"],
    [
        ["Root Layout",                "app/layout.tsx",                   "Global HTML shell, Providers, Navigation injection"],
        ["Home Page",                  "app/page.tsx",                     "Landing redirect"],
        ["Authentication Page",        "app/auth/",                        "Login / Sign-up form; Firebase Auth calls"],
        ["Quiz Page",                  "app/quiz/page.tsx",                "19-question quiz UI, scoring logic, POST /quiz"],
        ["Recommendations Page",       "app/recommendations/",            "POST /recommend, display stream/career/course cards"],
        ["Dashboard Page",             "app/dashboard/page.tsx",           "Stats, quick actions, career matches, events sidebar"],
        ["College Recommendations",    "app/college-recommendations/",    "GET /colleges/recommended with filters"],
        ["Colleges Page",              "app/colleges/",                   "All-colleges browser"],
        ["JK Colleges Page",           "app/jk-colleges/",               "Region-specific Jammu & Kashmir colleges"],
        ["Chatbot Page",               "app/chatbot/",                   "Career Buddy conversational interface"],
        ["Timeline Page",              "app/timeline/",                  "Exam & deadline tracker"],
        ["Settings Page",              "app/settings/",                  "Theme toggle, language, preferences"],
        ["Navigation Component",       "components/navigation.tsx",       "Top nav with links, notification bell, theme toggle"],
        ["Career Buddy Chat (Float)",   "components/career-buddy-chat.tsx","Floating chat widget available sitewide"],
        ["Providers",                  "components/providers.tsx",        "Wraps Firebase Auth context, Theme, Language"],
        ["API Config",                 "lib/api-config.ts",               "getBackendUrl() – resolves backend URL from localStorage / env"],
        ["useAuth Hook",               "hooks/use-auth.ts",               "Exposes Firebase user object and loading state"],
        ["useLanguage Hook",           "hooks/use-language.ts",           "i18n translation function t()"],
    ],
    col_widths=[2.2, 2.3, 3.5])
doc.add_paragraph()

add_heading(doc, "4.2  Backend Components", 2, MID_BLUE, 13)
styled_table(doc,
    ["Module / File", "Path", "Responsibility"],
    [
        ["FastAPI App",              "scripts/fastapi_backend.py",           "Main entry point; all API routes; ML model; CORS config"],
        ["StudentData Model",        "fastapi_backend.py::StudentData",      "Pydantic model – validates all quiz input fields (30+ fields)"],
        ["Stream ML Model",          "train_stream_model()",                 "RandomForestClassifier with 18-sample training set"],
        ["predict_stream()",         "fastapi_backend.py",                   "Runs RF inference on 5-feature vector"],
        ["stream_recommendations()", "fastapi_backend.py",                   "Course + career lookup for classic quiz stream"],
        ["emerging_career_recommendations()", "fastapi_backend.py",         "Recommendations for emerging tech quiz variant"],
        ["stream_selection_recommendations()", "fastapi_backend.py",        "Full career + degree recommendations for v2 quiz"],
        ["Enhanced Careers DB",      "scripts/enhanced_careers_database.py", "44 detailed career profiles; get_recommended_careers()"],
        ["Emerging Careers DB",      "scripts/emerging_careers_database.py", "14+ niche emerging careers; upskilling plans"],
        ["Colleges Dataset",         "scripts/colleges_dataset.py",          "India-wide college records; get_colleges_for_recommendation()"],
        ["Stream & Degrees DB",      "scripts/stream_degrees_database.py",   "Degree–to–career mappings per stream"],
    ],
    col_widths=[2.2, 2.8, 3.0])
doc.add_paragraph()

# ══════════════════════════════════════════════════════════════════════════════
# 5. DATA FLOW DIAGRAMS (Textual)
# ══════════════════════════════════════════════════════════════════════════════
add_heading(doc, "5. Data Flow", 1)

add_heading(doc, "5.1  Quiz Submission Flow", 2, MID_BLUE, 13)
steps_quiz = [
    ("Student", "Browser (Quiz Page)", "Selects answers for Q1–Q19"),
    ("Browser", "Frontend Logic",     "Computes scienceScore / commerceScore / artsScore; determines recommendedStream"),
    ("Browser", "FastAPI POST /quiz", "Sends { user_id, answers:{}, data: StudentData }"),
    ("FastAPI", "quiz_submissions{}",  "Stores raw answers indexed by user_id"),
    ("FastAPI", "quiz_features{}",     "Stores processed StudentData for later /recommend call"),
    ("FastAPI", "Browser",             "Returns QuizResponse { success:true, answer_count:19 }"),
    ("Browser", "localStorage",        "Saves quizAnswers, quizModelInput, recommendedStream"),
    ("Browser", "Student",             "Shows completion screen; links to /recommendations"),
]
t = doc.add_table(rows=1+len(steps_quiz), cols=4)
t.style = "Table Grid"
for i, h in enumerate(["#", "From", "To", "Data / Action"]):
    shade_cell(t.rows[0].cells[i], "1A3A5C")
    t.rows[0].cells[i].paragraphs[0].clear()
    run = t.rows[0].cells[i].paragraphs[0].add_run(h)
    run.bold=True; run.font.size=Pt(10); run.font.color.rgb=WHITE
for idx, (frm, to, data) in enumerate(steps_quiz):
    row = t.rows[idx+1]
    shade_cell(row.cells[0], "F4F6F8" if idx%2==0 else "FFFFFF")
    shade_cell(row.cells[1], "F4F6F8" if idx%2==0 else "FFFFFF")
    shade_cell(row.cells[2], "F4F6F8" if idx%2==0 else "FFFFFF")
    shade_cell(row.cells[3], "F4F6F8" if idx%2==0 else "FFFFFF")
    row.cells[0].paragraphs[0].add_run(str(idx+1)).font.size = Pt(10)
    row.cells[1].paragraphs[0].add_run(frm).font.size = Pt(10)
    row.cells[2].paragraphs[0].add_run(to).font.size = Pt(10)
    row.cells[3].paragraphs[0].add_run(data).font.size = Pt(10)
for row in t.rows:
    row.cells[0].width = Inches(0.4)
    row.cells[1].width = Inches(1.5)
    row.cells[2].width = Inches(1.8)
    row.cells[3].width = Inches(4.3)
doc.add_paragraph()

add_heading(doc, "5.2  Recommendation Flow", 2, MID_BLUE, 13)
steps_rec = [
    ("Browser",   "FastAPI POST /recommend", "{ user_id, data: StudentData }"),
    ("FastAPI",   "Detect quiz version",      "recommended_stream → stream_selection; tech_interest → emerging; else → classic"),
    ("FastAPI",   "predict_stream() [classic]","RF model returns 'Science' / 'Commerce' / 'Arts'"),
    ("FastAPI",   "enhanced_careers_database","get_recommended_careers(stream, defense_interest, work_env, career_priority, …)"),
    ("FastAPI",   "colleges_dataset",          "get_colleges_for_recommendation(stream, income, region, study_pref)"),
    ("FastAPI",   "Browser",                   "RecommendResponse { predicted_stream, courses[4], career_paths[6] }"),
    ("Browser",   "Student",                   "Renders stream badge, course list, career cards"),
]
t2 = doc.add_table(rows=1+len(steps_rec), cols=4)
t2.style = "Table Grid"
for i, h in enumerate(["#", "From", "To", "Data / Action"]):
    shade_cell(t2.rows[0].cells[i], "1A3A5C")
    t2.rows[0].cells[i].paragraphs[0].clear()
    run = t2.rows[0].cells[i].paragraphs[0].add_run(h)
    run.bold=True; run.font.size=Pt(10); run.font.color.rgb=WHITE
for idx, (frm, to, data) in enumerate(steps_rec):
    row = t2.rows[idx+1]
    for ci in range(4):
        shade_cell(row.cells[ci], "F4F6F8" if idx%2==0 else "FFFFFF")
    row.cells[0].paragraphs[0].add_run(str(idx+1)).font.size=Pt(10)
    row.cells[1].paragraphs[0].add_run(frm).font.size=Pt(10)
    row.cells[2].paragraphs[0].add_run(to).font.size=Pt(10)
    row.cells[3].paragraphs[0].add_run(data).font.size=Pt(10)
for row in t2.rows:
    row.cells[0].width=Inches(0.4); row.cells[1].width=Inches(1.5)
    row.cells[2].width=Inches(2.0); row.cells[3].width=Inches(4.1)
doc.add_paragraph()

# ══════════════════════════════════════════════════════════════════════════════
# 6. TECHNOLOGY STACK
# ══════════════════════════════════════════════════════════════════════════════
add_heading(doc, "6. Technology Stack", 1)
styled_table(doc,
    ["Layer", "Technology", "Version", "Rationale"],
    [
        ["Frontend Framework",    "Next.js (React)",      "14.2.16",   "App Router, SSR, file-based routing; production-grade React"],
        ["Language (Frontend)",   "TypeScript",           "5.x",       "Type safety; reduces runtime bugs across large component tree"],
        ["Styling",               "Tailwind CSS",         "4.1.x",     "Utility-first; rapid responsive layout development"],
        ["UI Component Library",  "Radix UI",             "Various",   "Accessible, unstyled primitives; consistent ARIA compliance"],
        ["Authentication",        "Firebase Auth",        "Latest",    "Managed identity; email/password + extensible to OAuth"],
        ["Backend Framework",     "FastAPI",              "0.104.1",   "High-performance Python API; auto Swagger docs; async support"],
        ["ASGI Server",           "Uvicorn (with reload)","0.24.0",    "Production-grade ASGI; hot-reload for development"],
        ["Data Validation",       "Pydantic",             "2.5.0",     "Schema validation for all API request/response models"],
        ["ML Library",            "scikit-learn",         "≥ 1.5.0",  "RandomForestClassifier; lightweight; no GPU required"],
        ["Icons",                 "Lucide React",         "0.454.0",   "Consistent icon set; tree-shakable"],
        ["Charts",                "Recharts",             "2.15.4",    "Declarative React chart library for progress/stats visuals"],
        ["Package Manager",       "npm",                  "Latest",    "Node package management; scripts for dev/build/backend"],
        ["Python Env",            "venv (.venv)",         "Python 3.11+","Isolated Python environment per project"],
    ],
    col_widths=[2.0, 1.8, 1.0, 3.2])
doc.add_paragraph()

# ══════════════════════════════════════════════════════════════════════════════
# 7. DIRECTORY STRUCTURE
# ══════════════════════════════════════════════════════════════════════════════
add_heading(doc, "7. Directory Structure", 1)
add_body(doc, "Key directories and their architectural significance:")
styled_table(doc,
    ["Path", "Type", "Architectural Role"],
    [
        ["app/",                        "Frontend",  "Next.js App Router root; each subfolder = a route segment"],
        ["app/api/",                     "Frontend",  "Next.js Route Handlers (server-side API proxies if needed)"],
        ["app/auth/",                    "Frontend",  "Authentication pages"],
        ["app/quiz/",                    "Frontend",  "19-question stream-selection quiz"],
        ["app/dashboard/",              "Frontend",  "Main user dashboard"],
        ["app/recommendations/",        "Frontend",  "Career recommendation results page"],
        ["app/college-recommendations/","Frontend",  "College filtering results page"],
        ["app/jk-colleges/",            "Frontend",  "Region-specific Jammu & Kashmir college page"],
        ["app/chatbot/",                "Frontend",  "Career Buddy chatbot page"],
        ["app/timeline/",               "Frontend",  "Exam and scholarship timeline"],
        ["components/",                 "Frontend",  "Shared React components (Navigation, Chatbot widget, UI kit)"],
        ["components/ui/",              "Frontend",  "Radix-UI based primitive components (Button, Card, Badge, etc.)"],
        ["hooks/",                      "Frontend",  "Custom React hooks: useAuth, useLanguage"],
        ["lib/",                        "Frontend",  "Utility functions: api-config.ts (getBackendUrl)"],
        ["styles/",                     "Frontend",  "Global CSS tokens"],
        ["scripts/",                    "Backend",   "FastAPI application and all Python database modules"],
        ["scripts/fastapi_backend.py",  "Backend",   "Main API server: routes, ML model, recommendation logic"],
        ["scripts/enhanced_careers_database.py","Backend","44-career profile database with filtering functions"],
        ["scripts/emerging_careers_database.py","Backend","Niche/emerging career profiles"],
        ["scripts/colleges_dataset.py", "Backend",  "India-wide college records + get_colleges_for_recommendation()"],
        ["scripts/stream_degrees_database.py","Backend","Stream-to-degree-to-career mapping"],
        [".env.local",                  "Config",    "Firebase keys + NEXT_PUBLIC_BACKEND_URL"],
        ["next.config.mjs",             "Config",    "Next.js build configuration"],
        ["package.json",                "Config",    "Scripts: dev, backend, backend:install, build, start"],
    ],
    col_widths=[2.8, 1.0, 4.2])
doc.add_paragraph()

# ══════════════════════════════════════════════════════════════════════════════
# 8. API ARCHITECTURE
# ══════════════════════════════════════════════════════════════════════════════
add_heading(doc, "8. REST API Architecture", 1)
add_body(doc,
    "The FastAPI backend exposes a documented REST API (auto-generated Swagger UI at "
    "http://localhost:8000/docs). All APIs are versioned implicitly at v1 through URL paths.")

add_heading(doc, "8.1  CORS Configuration", 2, MID_BLUE, 13)
add_body(doc,
    "CORSMiddleware restricts origins to http://localhost:3000 and http://localhost:3001. "
    "All HTTP methods and headers are permitted. This must be updated to production domains "
    "before deployment.")

add_heading(doc, "8.2  Endpoint Summary", 2, MID_BLUE, 13)
styled_table(doc,
    ["Endpoint", "Method", "Auth Required", "Quiz Version Handled"],
    [
        ["GET /",                     "GET",  "No",  "–"],
        ["GET /health",               "GET",  "No",  "–"],
        ["POST /quiz",                "POST", "Yes (user_id)", "All versions"],
        ["POST /recommend",           "POST", "Yes (user_id)", "stream-selection-v2 / emerging-v2 / classic"],
        ["GET /colleges",             "GET",  "No",  "–"],
        ["GET /colleges/recommended", "GET",  "No",  "Stream + filter params"],
    ],
    col_widths=[2.2, 0.9, 1.5, 3.4])
doc.add_paragraph()

add_heading(doc, "8.3  Backend URL Resolution (Frontend)", 2, MID_BLUE, 13)
add_body(doc, "Priority order for resolving NEXT_PUBLIC_BACKEND_URL:")
add_bullet(doc, "1. localStorage key: careerpro-backend-url (runtime override via browser console)")
add_bullet(doc, "2. Environment variable: NEXT_PUBLIC_BACKEND_URL in .env.local")
add_bullet(doc, "3. Hardcoded fallback: http://localhost:8000")

# ══════════════════════════════════════════════════════════════════════════════
# 9. ML ARCHITECTURE
# ══════════════════════════════════════════════════════════════════════════════
add_heading(doc, "9. Machine Learning Architecture", 1)

add_heading(doc, "9.1  Training Data", 2, MID_BLUE, 13)
add_body(doc,
    "The Random Forest model is trained on startup (train_stream_model()) using 18 "
    "hand-crafted student profiles representing typical Science, Commerce, and Arts students. "
    "The feature matrix X is 18×5 and labels y = ['Science'×5, 'Commerce'×5, 'Arts'×5, + 3 extras].")

add_heading(doc, "9.2  Feature Engineering", 2, MID_BLUE, 13)
styled_table(doc,
    ["Feature", "Source", "Range", "Encoding"],
    [
        ["math_score",        "Q1 answer",     "0–100",  "Excellent=90, Good=76, Average=53, Struggling=30"],
        ["science_score",     "Q2 answer",     "0–100",  "Same mapping as math_score"],
        ["logical_reasoning", "Q4 answer",     "0–100",  "Excellent=85, Good=70, Average=55, Struggling=35"],
        ["creativity",        "Q3/Q9 answers", "0–100",  "Arts-dominant answers add +8 per keyword"],
        ["interests_encoded", "Q5 answer",     "0 / 1 / 2", "science=0, commerce=1, arts=2 (keyword matching)"],
    ],
    col_widths=[1.8, 1.5, 0.9, 3.8])
doc.add_paragraph()

add_heading(doc, "9.3  Recommendation Engine Layers", 2, MID_BLUE, 13)
styled_table(doc,
    ["Layer", "Function", "Data Module"],
    [
        ["Layer 1: Stream Prediction",  "RF classifier → Science / Commerce / Arts",  "fastapi_backend.py::train_stream_model"],
        ["Layer 2: Career Filtering",   "Filter 44+ careers by defense, environment, strengths, income goals", "enhanced_careers_database.py::get_recommended_careers"],
        ["Layer 3: Degree Mapping",     "Map predicted stream to 4–5 recommended degrees", "fastapi_backend.py::stream_selection_recommendations"],
        ["Layer 4: College Filtering",  "Filter colleges by stream, income bracket, region, mobility", "colleges_dataset.py::get_colleges_for_recommendation"],
        ["Layer 5: Emerging Careers",   "Alternative engine for tech-interest driven quiz",  "emerging_careers_database.py::get_top_emerging_careers"],
    ],
    col_widths=[2.2, 3.3, 2.5])
doc.add_paragraph()

add_heading(doc, "9.4  Stream Scoring Algorithm (Frontend Pre-processing)", 2, MID_BLUE, 13)
add_body(doc,
    "Before calling the backend, the frontend quiz page implements a weighted scoring algorithm "
    "to pre-calculate stream affinity scores. These scores are included in StudentData sent to "
    "the backend and also stored in localStorage for Dashboard display.")

styled_table(doc,
    ["Input Question", "Science Weight", "Commerce Weight", "Arts Weight"],
    [
        ["Q1 – Math (Excellent)",          "+30",  "+25",  "+0"],
        ["Q2 – Science (Excellent)",       "+30",  "+0",   "+0"],
        ["Q3 – Language (Excellent)",      "+0",   "+15",  "+30"],
        ["Q4 – Reasoning (Excellent)",     "+20",  "+20",  "+0"],
        ["Q5 – Interests (Technology)",    "+25",  "+0",   "+0"],
        ["Q5 – Interests (Business/Law)",  "+0",   "+30",  "+30"],
        ["Q7 – Career (Defense/Engineer)", "+10",  "+0",   "+0 (–Arts boost)"],
        ["Q15 – IAS/IPS/Police",           "+0",   "+5",   "+15"],
    ],
    col_widths=[3.0, 1.3, 1.5, 1.3])
doc.add_paragraph()
add_body(doc, "All scores are normalised to 0–100 scale. The highest-scoring stream is recommended with confidence level: high (>75), medium (60–75), low (<60).", italic=True)

# ══════════════════════════════════════════════════════════════════════════════
# 10. AUTHENTICATION ARCHITECTURE
# ══════════════════════════════════════════════════════════════════════════════
add_heading(doc, "10. Authentication Architecture", 1)
add_body(doc,
    "Firebase Authentication handles all identity management. The frontend uses the Firebase "
    "JavaScript SDK. Access control is enforced client-side using the useAuth hook.")

styled_table(doc,
    ["Component", "Role"],
    [
        ["Firebase Console",          "Project configuration; API keys stored in .env.local"],
        ["Firebase JS SDK (frontend)","createUserWithEmailAndPassword(), signInWithEmailAndPassword(), onAuthStateChanged()"],
        ["useAuth() hook",            "Wraps onAuthStateChanged(); exposes { user, loading } to all pages"],
        ["Route Protection",          "useEffect checks !user && !loading → router.push('/auth')"],
        ["user.uid",                  "Firebase UID passed as user_id in all API requests to identify the user"],
    ],
    col_widths=[2.2, 5.0])
doc.add_paragraph()

add_body(doc, "Note: The FastAPI backend currently trusts the user_id sent in request body. In production, Firebase ID tokens should be verified server-side using the Firebase Admin SDK.", italic=True)

# ══════════════════════════════════════════════════════════════════════════════
# 11. STATE MANAGEMENT
# ══════════════════════════════════════════════════════════════════════════════
add_heading(doc, "11. State Management", 1)
add_body(doc, "CareerPro uses localStorage for cross-page state persistence alongside React component state:")

styled_table(doc,
    ["localStorage Key", "Purpose", "Set By", "Consumed By"],
    [
        ["quizAnswers",           "Raw quiz answers { 1:'option', 2:'option', …}", "Quiz Page (on submit)", "Dashboard, Recommendations"],
        ["quizModelInput",        "Computed StudentData object",                   "Quiz Page (on submit)", "Dashboard, Recommendations"],
        ["quizCompleted",         "Boolean flag: true after submit",               "Quiz Page",             "Dashboard, Recommendations"],
        ["quizVersion",           "stream-selection-v1 / emerging-v2 etc.",        "Quiz Page",             "Recommendations page"],
        ["recommendedStream",     "Science / Commerce / Arts",                     "Quiz Page",             "Dashboard hero section"],
        ["careerpro-backend-url", "Override backend URL at runtime",               "Browser console",       "getBackendUrl() utility"],
        ["quizAnswersDraft",      "Auto-saved draft for mid-quiz resume",           "Quiz Page (every change)", "Quiz Page (on mount)"],
    ],
    col_widths=[2.0, 2.3, 1.8, 2.0])
doc.add_paragraph()

# ══════════════════════════════════════════════════════════════════════════════
# 12. ERROR HANDLING & FALLBACKS
# ══════════════════════════════════════════════════════════════════════════════
add_heading(doc, "12. Error Handling & Fallback Architecture", 1)
styled_table(doc,
    ["Scenario", "Handling Strategy", "User Impact"],
    [
        ["Backend unreachable during quiz",        "Try-catch in handleSubmit(); error state shown in UI",                       "Error message; quiz draft preserved"],
        ["Backend unreachable during recommend",   "try-catch; dashboard shows mock data minus backend recommendations",          "Partial dashboard visible"],
        ["No quiz data in /recommend",             "HTTP 400 with descriptive error message",                                    "User prompted to take quiz"],
        ["No colleges match all filters",          "Fallback: get_colleges_for_recommendation(stream only)",                     "Stream-filtered results shown"],
        ["No career matches for profile",          "stream_recommendations() uses generic fallback lists per stream",            "Generic career options shown"],
        ["Unauthenticated page access",            "useEffect redirect to /auth",                                                "Seamless redirect to login"],
        ["localStorage parse error (draft)",       "try-catch in useEffect; draft silently dropped",                            "Fresh quiz starts"],
    ],
    col_widths=[2.5, 3.0, 2.5])
doc.add_paragraph()

# ══════════════════════════════════════════════════════════════════════════════
# 13. DEPLOYMENT ARCHITECTURE
# ══════════════════════════════════════════════════════════════════════════════
add_heading(doc, "13. Deployment Architecture", 1)

add_heading(doc, "13.1  Development (Local)", 2, MID_BLUE, 13)
styled_table(doc,
    ["Service", "Command", "URL"],
    [
        ["Next.js Frontend", "npm run dev",     "http://localhost:3000 (fallback: 3001 if 3000 busy)"],
        ["FastAPI Backend",  "npm run backend", "http://localhost:8000  |  Docs: /docs"],
    ],
    col_widths=[1.8, 2.2, 4.0])
doc.add_paragraph()
add_body(doc, "Backend uses Uvicorn with --reload flag for hot-restart on code changes.")

add_heading(doc, "13.2  Production Deployment (Recommended)", 2, MID_BLUE, 13)
styled_table(doc,
    ["Service", "Recommended Platform", "Notes"],
    [
        ["Next.js Frontend",  "Vercel",                "Zero-config Next.js hosting; env vars via Vercel dashboard"],
        ["FastAPI Backend",   "Railway / Render / AWS EC2", "Uvicorn behind Gunicorn or via Docker; update CORS origins"],
        ["Firebase Auth",     "Firebase Console (Google)", "No infrastructure required; managed by Google"],
        ["Colleges / Career DB","In-memory → PostgreSQL","Replace Python dict with SQLAlchemy + Alembic migrations"],
    ],
    col_widths=[1.8, 2.5, 3.7])
doc.add_paragraph()

# ══════════════════════════════════════════════════════════════════════════════
# 14. QUALITY ATTRIBUTES
# ══════════════════════════════════════════════════════════════════════════════
add_heading(doc, "14. Architectural Quality Attributes", 1)
styled_table(doc,
    ["Quality Attribute", "Mechanism", "Current Status"],
    [
        ["Performance",     "FastAPI async handlers; scikit-learn in-process inference; no DB round-trips", "< 200 ms typical response"],
        ["Scalability",     "Stateless API; quiz_submissions dict swappable for Redis/DB",                  "Horizontal scale ready"],
        ["Security",        "Firebase JWT; CORS restricted; .env for secrets; no secrets in code",          "Good for demo; needs Firebase Admin SDK for production"],
        ["Reliability",     "Fallback functions at every recommendation layer",                              "Graceful degradation implemented"],
        ["Maintainability", "Isolated Python DB modules; TypeScript types; separated concerns",              "Adding new careers/colleges = edit one file"],
        ["Usability",       "Radix-UI ARIA, progress bar, draft save, responsive layout",                   "Accessible and mobile-friendly"],
        ["Testability",     "6+ Python test scripts; test_enhanced_system.py, test_location_colleges.py",  "Unit + integration tests present"],
    ],
    col_widths=[1.8, 3.5, 2.7])
doc.add_paragraph()

# ══════════════════════════════════════════════════════════════════════════════
# 15. ARCHITECTURAL DECISIONS (ADR)
# ══════════════════════════════════════════════════════════════════════════════
add_heading(doc, "15. Architectural Decision Records (ADR)", 1)

adrs = [
    ("ADR-01", "Use Next.js 14 App Router",
     "Need server-side rendering, file-based routing, and seamless React integration.",
     "Next.js 14 with App Router chosen over Vite + React for built-in routing and SSR capabilities.",
     "Tight coupling to Vercel's deployment model; migration from Pages Router requires refactor."),
    ("ADR-02", "Use FastAPI for the Backend",
     "Require fast REST API development with auto-documentation and type-safe request models.",
     "FastAPI with Pydantic chosen over Django REST / Flask for speed, async support, and auto Swagger.",
     "In-memory state (quiz_submissions) is lost on server restart; must be replaced with a database for production."),
    ("ADR-03", "Use scikit-learn RandomForest (not Deep Learning)",
     "Need interpretable, fast-startup, CPU-only ML for stream prediction.",
     "RandomForestClassifier with 120 estimators trained at startup on 18 samples. No GPU, no model file I/O.",
     "Limited training data means accuracy depends on heuristic scoring from Q1–Q19 rather than large datasets."),
    ("ADR-04", "Use localStorage for Cross-Page State",
     "No backend database yet; need quiz answers to persist across page navigations.",
     "localStorage chosen for simplicity. Structured keys (quizAnswers, quizModelInput) for typed access.",
     "Data is not shared across devices or browsers. User clearing localStorage loses quiz progress."),
    ("ADR-05", "Store Career/College Data as Python Modules",
     "Need a structured, easily editable data store without setting up a full database for v1.",
     "Python .py files with dictionaries/lists. Functions like get_recommended_careers() act as query layer.",
     "Not queryable with SQL; filtering is done in Python loops. Must migrate to DB for large-scale data."),
]

for adr_id, title, context, decision, consequences in adrs:
    add_heading(doc, f"{adr_id}: {title}", 2, MID_BLUE, 13)
    t = doc.add_table(rows=4, cols=2)
    t.style = "Table Grid"
    for label, value, color in [
        ("Context",      context,      "EEF4FB"),
        ("Decision",     decision,     "E8F6EF"),
        ("Consequences", consequences, "FEF9E7"),
    ]:
        pass
    labels = ["Context", "Decision", "Consequences"]
    values = [context, decision, consequences]
    fills  = ["EEF4FB", "E8F6EF", "FEF9E7"]

    t.rows[0].cells[0].merge(t.rows[0].cells[1])
    t.rows[0].cells[0].paragraphs[0].clear()
    hdr = t.rows[0].cells[0].paragraphs[0].add_run(f"{adr_id} – {title}")
    hdr.bold = True; hdr.font.size = Pt(11); hdr.font.color.rgb = WHITE
    shade_cell(t.rows[0].cells[0], "266BB3")

    for i in range(3):
        row = t.rows[i+1]
        shade_cell(row.cells[0], "E8F0F7")
        shade_cell(row.cells[1], fills[i])
        row.cells[0].paragraphs[0].add_run(labels[i]).font.size = Pt(10)
        row.cells[1].paragraphs[0].add_run(values[i]).font.size = Pt(10)
        row.cells[0].width = Inches(1.5)
        row.cells[1].width = Inches(5.5)
    doc.add_paragraph()

# ══════════════════════════════════════════════════════════════════════════════
# 16. TESTING ARCHITECTURE
# ══════════════════════════════════════════════════════════════════════════════
add_heading(doc, "16. Testing Architecture", 1)
styled_table(doc,
    ["Test File", "Type", "What It Tests"],
    [
        ["test_enhanced_system.py",       "Integration", "End-to-end quiz → /quiz → /recommend flow; all 3 streams"],
        ["test_enhanced_v2.py",           "Integration", "Commerce-specialist and Arts-specialist paths"],
        ["test_location_colleges.py",     "Unit",        "College filtering by region, income bracket, mobility"],
        ["test_frontend_api.py",          "Integration", "HTTP calls to all backend endpoints; timing checks"],
        ["test_full_flow.py",             "E2E",         "Complete user journey: quiz → recommend → colleges"],
        ["test_recommendations_flow.py",  "Integration", "Recommendation engine with varied StudentData"],
        ["test_commerce_fix.py",          "Regression",  "Commerce stream career edge cases"],
        ["test_recommendation.py",        "Unit",        "predict_stream() function accuracy"],
        ["scripts/test_e2e_emerging.py",  "E2E",         "Emerging careers quiz and recommendation flow"],
        ["scripts/test_fastapi_client.py","Integration", "FastAPI client-side call coverage"],
        ["scripts/test_stream_selection.py","Integration","Stream selection quiz version handling"],
    ],
    col_widths=[2.5, 1.2, 4.3])
doc.add_paragraph()

# ══════════════════════════════════════════════════════════════════════════════
# SAVE
# ══════════════════════════════════════════════════════════════════════════════
output = r"c:\Users\ashit\Downloads\CareerPro01-main\CareerPro01-main\architecture_sepm.docx"
doc.save(output)
print(f"Saved → {output}")
