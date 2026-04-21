"use client"

import { useState, useEffect } from "react"
import { useRouter } from "next/navigation"
import { Button } from "@/components/ui/button"
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { Progress } from "@/components/ui/progress"
import { RadioGroup, RadioGroupItem } from "@/components/ui/radio-group"
import { Label } from "@/components/ui/label"
import { useAuth } from "@/hooks/use-auth"
import { Navigation } from "@/components/navigation"
import { BookOpen, CheckCircle, AlertCircle } from "lucide-react"
import { getBackendUrl } from "@/lib/api-config"

interface Question {
  id: number
  question: string
  options: string[]
  category: string
  section: string
}

const quizQuestions: Question[] = [
  // SECTION 1: Subject Aptitude Assessment
  {
    id: 1,
    question: "How comfortable are you with Mathematics?",
    options: [
      "Excellent - Math is my strong subject",
      "Good - I enjoy math and do well",
      "Average - I can do basic math",
      "Struggling - Math is difficult for me",
      "Haven't tried seriously yet",
    ],
    category: "aptitude",
    section: "Math Aptitude",
  },
  {
    id: 2,
    question: "How strong are you in Science (Physics, Chemistry, Biology)?",
    options: [
      "Excellent - Love experiments and science concepts",
      "Good - Understand most concepts",
      "Average - Can manage with effort",
      "Struggling - Find it difficult",
      "Haven't studied seriously yet",
    ],
    category: "aptitude",
    section: "Science Aptitude",
  },
  {
    id: 3,
    question: "How comfortable are you with Languages (English, Regional language)?",
    options: [
      "Excellent - Strong verbal and written skills",
      "Good - Can communicate clearly",
      "Average - Can manage with effort",
      "Struggling - Find language subjects difficult",
      "Haven't focused on this yet",
    ],
    category: "aptitude",
    section: "Language Aptitude",
  },
  {
    id: 4,
    question: "How strong is your Logical Reasoning and Problem-Solving?",
    options: [
      "Excellent - I solve puzzles and logic problems easily",
      "Good - I can work through complex problems",
      "Average - Some problems are challenging",
      "Struggling - I find it hard to think logically",
      "Not sure about this",
    ],
    category: "aptitude",
    section: "Reasoning Ability",
  },
  // SECTION 2: Interest Areas
  {
    id: 5,
    question: "Which subjects/topics do you enjoy the most?",
    options: [
      "Technology, Programming, Building apps/software",
      "Medicine, Healthcare, Helping people recover",
      "Business, Economics, Making money and profit",
      "Law, Social issues, Rules and regulations",
      "Arts, Literature, History, Culture",
      "Multiple interests - can't decide",
    ],
    category: "interest",
    section: "Subject Interest",
  },
  {
    id: 6,
    question: "What kind of activities excite you?",
    options: [
      "Building things - create new projects, code, design",
      "Experimenting - test ideas, work in lab, research",
      "Solving business problems - strategy, organizing, profit",
      "Helping others - teaching, consulting, counseling",
      "Creative work - writing, art, music, design",
      "Mixed or not sure",
    ],
    category: "interest",
    section: "Activity Preference",
  },

  // SECTION 3: Career Vision
  {
    id: 7,
    question: "What kind of career appeals to you most?",
    options: [
      "High-tech career - Software engineer, AI specialist, Data Scientist",
      "Medical career - Doctor, Dentist, Surgeon, Nursing",
      "Business career - MBA professional, Entrepreneur, Finance expert, CA",
      "Defense & Government - Army, Navy, Air Force, IAS, IPS, Police",
      "Law & Service - Lawyer, Judge, Social worker, NGO",
      "Creative career - Designer, Artist, Writer, Filmmaker",
      "Still exploring - want to keep options open",
    ],
    category: "career",
    section: "Career Vision",
  },
  {
    id: 8,
    question: "What is most important in your future career?",
    options: [
      "High salary and financial security",
      "Job stability and government jobs",
      "Making a social/environmental impact",
      "Being my own boss and entrepreneurship",
      "Creative freedom and personal growth",
      "Work-life balance and flexibility",
    ],
    category: "career",
    section: "Career Priority",
  },

  // SECTION 4: Strengths & Skills
  {
    id: 9,
    question: "What are your natural strengths?",
    options: [
      "Technical and analytical - numbers, logic, coding",
      "Scientific mind - curiosity, experiments, research",
      "Communication - speaking, writing, presenting",
      "Leadership - organizing people, decision making",
      "Creativity - imagination, design, innovation",
      "Multiple strengths - flexible and adaptable",
    ],
    category: "strength",
    section: "Natural Strengths",
  },
  {
    id: 10,
    question: "How do you work best?",
    options: [
      "Solo - deep focus, independent work",
      "In small teams - collaboration with peers",
      "In large groups - managing and coordinating",
      "With customers/clients - helping and liaising",
      "Flexibly - can adapt to any environment",
    ],
    category: "strength",
    section: "Work Style",
  },

  // SECTION 5: Education Commitment
  {
    id: 11,
    question: "How much education are you willing to pursue?",
    options: [
      "Shorter duration (2-3 years) - Quick to workforce",
      "Standard (3-4 years) - Bachelor's degree",
      "Longer duration (5+ years) - Medical/specialized programs",
      "Flexible - Depends on the path",
    ],
    category: "commitment",
    section: "Education Duration",
  },
  {
    id: 12,
    question: "What is your study approach?",
    options: [
      "Theory-focused - Want to understand deep concepts",
      "Practical-focused - Prefer hands-on learning and projects",
      "Both equally - Need balance of theory and practice",
      "Self-paced - Online learning and flexibility",
      "Traditional classroom - Structured and guided",
    ],
    category: "commitment",
    section: "Learning Style",
  },

  // SECTION 6: Academic Timing & Self-assessment
  {
    id: 13,
    question: "Which class are you currently in (or just completed)?",
    options: [
      "Class 9 — Preparing for Class 10 stream choice",
      "Class 10 — Need to choose stream (Science/Commerce/Arts) now",
      "Class 11 — Already chose a stream, exploring careers",
      "Class 12 — Looking ahead to college admissions",
      "Post-12th — Looking for career direction after boards",
    ],
    category: "timing",
    section: "Current Class",
  },
  {
    id: 14,
    question: "Honestly — how are you performing overall in school right now?",
    options: [
      "Top of class — Consistently 90%+ in most subjects",
      "Above average — 75-90% in most subjects",
      "Average — 55-75%, doing reasonably well",
      "Below average — Struggling in several subjects",
      "Inconsistent — Strong in some, weak in others",
    ],
    category: "compatibility",
    section: "Overall Academic Strength",
  },
  // SECTION 7: Defense & Government Career Interest
  {
    id: 15,
    question: "Are you interested in a career in Defense or Government Services?",
    options: [
      "Very interested — Army / Navy / Air Force Officer (NDA/CDS route)",
      "Interested in Civil Services — IAS / IPS / IFS (UPSC route)",
      "Interested in Police / Paramilitary — SI, Inspector, CRPF, BSF, CISF",
      "Interested in Government PSU / Railway / Banking jobs",
      "Open to it — if it matches my profile",
      "Not interested — Prefer private sector or entrepreneurship",
    ],
    category: "defense",
    section: "Defense & Government Interest",
  },
  {
    id: 16,
    question: "What type of work environment do you prefer?",
    options: [
      "Outdoor / Field work — nature, physical activity, travel",
      "Indoor / Office work — desk, analysis, meetings",
      "Technical Lab / Research environment",
      "Creative studio — designing, writing, performing",
      "Mix of both — flexible with environment",
    ],
    category: "environment",
    section: "Work Environment",
  },
  // SECTION 8: Location & Income (for college recommendations)
  {
    id: 17,
    question: "Which region of India do you currently live in?",
    options: [
      "Jammu & Kashmir / Ladakh",
      "North India — Delhi, UP, Haryana, Punjab, Uttarakhand, Himachal Pradesh",
      "West India — Maharashtra, Gujarat, Rajasthan, Goa",
      "South India — Tamil Nadu, Kerala, Karnataka, Andhra Pradesh, Telangana",
      "East India — West Bengal, Bihar, Odisha, Jharkhand",
      "North-East India — Assam, Meghalaya, Manipur, Tripura and others",
      "Central India — Madhya Pradesh, Chhattisgarh",
    ],
    category: "location",
    section: "Home Region",
  },
  {
    id: 18,
    question: "Are you willing to relocate for your college education?",
    options: [
      "Yes — willing to study anywhere in India for the best college",
      "Prefer nearby states — open to 1-2 states away from home",
      "Prefer my home state — want to stay close to family",
      "Only my home city / district — must stay near home",
    ],
    category: "location",
    section: "Study Location Preference",
  },
  {
    id: 19,
    question: "What is your family's approximate annual income? (This helps us recommend colleges you can actually afford)",
    options: [
      "Below ₹2.5 LPA — Government colleges & scholarship focus",
      "₹2.5 – 5 LPA — Can manage government + some affordable private",
      "₹5 – 10 LPA — Open to mid-range private colleges",
      "₹10 – 25 LPA — Can consider most colleges including good private",
      "Above ₹25 LPA — Open to all options including top private/deemed",
    ],
    category: "income",
    section: "Family Income",
  },
]

export default function QuizPage() {
  const BACKEND_URL = getBackendUrl()
  const { user, loading } = useAuth()
  const router = useRouter()
  const [currentQuestion, setCurrentQuestion] = useState(0)
  const [answers, setAnswers] = useState<Record<number, string>>({})
  const [isSubmitting, setIsSubmitting] = useState(false)
  const [quizCompleted, setQuizCompleted] = useState(false)
  const [submitError, setSubmitError] = useState("")

  useEffect(() => {
    if (!loading && !user) {
      router.push("/auth")
    }
  }, [user, loading, router])

  useEffect(() => {
    const savedDraft = localStorage.getItem("quizAnswersDraft")
    if (savedDraft) {
      try {
        setAnswers(JSON.parse(savedDraft))
      } catch (error) {
        console.error("Failed to parse quiz draft:", error)
      }
    }
  }, [])

  useEffect(() => {
    localStorage.setItem("quizAnswersDraft", JSON.stringify(answers))
  }, [answers])

  if (loading) {
    return (
      <div className="min-h-screen bg-background flex items-center justify-center">
        <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-primary"></div>
      </div>
    )
  }

  if (!user) return null

  const handleAnswerChange = (value: string) => {
    setAnswers((prev) => ({
      ...prev,
      [quizQuestions[currentQuestion].id]: value,
    }))
  }

  const handleNext = () => {
    if (currentQuestion < quizQuestions.length - 1) {
      setCurrentQuestion((prev) => prev + 1)
    }
  }

  const handlePrevious = () => {
    if (currentQuestion > 0) {
      setCurrentQuestion((prev) => prev - 1)
    }
  }

  const handleSubmit = async () => {
    setIsSubmitting(true)
    setSubmitError("")

    // Calculate aptitude scores for each stream
    const q1 = answers[1]?.toLowerCase() || "" // Math
    const q2 = answers[2]?.toLowerCase() || "" // Science
    const q3 = answers[3]?.toLowerCase() || "" // Language
    const q4 = answers[4]?.toLowerCase() || "" // Reasoning
    const q5 = answers[5]?.toLowerCase() || "" // Interest
    const q6 = answers[6]?.toLowerCase() || "" // Activity
    const q7 = answers[7]?.toLowerCase() || "" // Career vision
    const q8 = answers[8]?.toLowerCase() || "" // Career priority
    const q9 = answers[9]?.toLowerCase() || "" // Strengths
    const q10 = answers[10]?.toLowerCase() || "" // Work style
    const q11 = answers[11]?.toLowerCase() || "" // Education duration
    const q12 = answers[12]?.toLowerCase() || "" // Learning style
    const q14 = answers[14]?.toLowerCase() || "" // Overall strength
    const q15 = answers[15] || "" // Defense / Government interest
    const q16 = answers[16]?.toLowerCase() || "" // Work environment
    const q17 = answers[17] || "" // Home region
    const q18 = answers[18]?.toLowerCase() || "" // Study location preference
    const q19 = answers[19] || "" // Family income

    // Science Stream Scoring (Math + Science + Reasoning)
    let scienceScore = 0
    if (q1.includes("excellent")) scienceScore += 30
    else if (q1.includes("good")) scienceScore += 20
    else if (q1.includes("average")) scienceScore += 10

    if (q2.includes("excellent")) scienceScore += 30
    else if (q2.includes("good")) scienceScore += 20
    else if (q2.includes("average")) scienceScore += 10

    if (q4.includes("excellent")) scienceScore += 20
    else if (q4.includes("good")) scienceScore += 15
    else if (q4.includes("average")) scienceScore += 8

    if (q5.includes("technology") || q5.includes("programming")) scienceScore += 25
    if (q6.includes("building") || q6.includes("experimenting")) scienceScore += 15
    if (q7.includes("high-tech") || q7.includes("engineer") || q7.includes("medical")) scienceScore += 20
    if (q9.includes("technical") || q9.includes("scientific")) scienceScore += 15
    // Defense boosts science for NDA/AFCAT (PCM required)
    if (q7.includes("defense") || q15.toLowerCase().includes("army") || q15.toLowerCase().includes("navy") || q15.toLowerCase().includes("air force")) {
      scienceScore += 10
    }

    // Commerce Stream Scoring (Math + Reasoning + Interest in business)
    let commerceScore = 0
    if (q1.includes("excellent")) commerceScore += 25
    else if (q1.includes("good")) commerceScore += 18
    else if (q1.includes("average")) commerceScore += 10

    if (q4.includes("excellent")) commerceScore += 20
    else if (q4.includes("good")) commerceScore += 15
    else if (q4.includes("average")) commerceScore += 8

    if (q3.includes("excellent")) commerceScore += 15
    else if (q3.includes("good")) commerceScore += 10

    if (q5.includes("business") || q5.includes("law")) commerceScore += 30
    if (q6.includes("solving business")) commerceScore += 20
    if (q7.includes("business") || q7.includes("entrepreneur") || q7.includes("finance")) commerceScore += 25
    if (q8.includes("high salary")) commerceScore += 15
    if (q9.includes("leadership")) commerceScore += 15
    if (q10.includes("large groups")) commerceScore += 10

    // Arts Stream Scoring (Language + Interests)
    let artsScore = 0
    if (q3.includes("excellent")) artsScore += 30
    else if (q3.includes("good")) artsScore += 20
    else if (q3.includes("average")) artsScore += 10

    if (q5.includes("arts") || q5.includes("law") || q5.includes("creative")) artsScore += 30
    if (q6.includes("creative") || q6.includes("helping")) artsScore += 20
    if (q7.includes("law") || q7.includes("creative") || q7.includes("entertainer")) artsScore += 25
    if (q8.includes("social") || q8.includes("creative") || q8.includes("freedom")) artsScore += 20
    if (q9.includes("communication") || q9.includes("creativity")) artsScore += 20
    if (q10.includes("small teams") || q10.includes("customers")) artsScore += 10
    // Civil Services/Police/IPS boosts arts
    if (q7.includes("law & service") || q15.toLowerCase().includes("ias") || q15.toLowerCase().includes("ips") || q15.toLowerCase().includes("police") || q15.toLowerCase().includes("paramilitary")) {
      artsScore += 15
      commerceScore += 5
    }

    // Normalize scores
    const maxScore = 200
    scienceScore = Math.min(100, (scienceScore / maxScore) * 100)
    commerceScore = Math.min(100, (commerceScore / maxScore) * 100)
    artsScore = Math.min(100, (artsScore / maxScore) * 100)

    // Determine recommended stream
    let recommendedStream = "Science"
    let streamConfidence = "medium"

    if (scienceScore > commerceScore && scienceScore > artsScore) {
      recommendedStream = "Science"
      if (scienceScore > 75) streamConfidence = "high"
      else if (scienceScore > 60) streamConfidence = "medium"
      else streamConfidence = "low"
    } else if (commerceScore > scienceScore && commerceScore > artsScore) {
      recommendedStream = "Commerce"
      if (commerceScore > 75) streamConfidence = "high"
      else if (commerceScore > 60) streamConfidence = "medium"
      else streamConfidence = "low"
    } else if (artsScore > scienceScore && artsScore > commerceScore) {
      recommendedStream = "Arts"
      if (artsScore > 75) streamConfidence = "high"
      else if (artsScore > 60) streamConfidence = "medium"
      else streamConfidence = "low"
    }

    // Parse home region from Q17 answer
    const homeRegion = q17.toLowerCase().includes("jammu") ? "jammu & kashmir"
      : q17.toLowerCase().includes("north india") ? "north india"
      : q17.toLowerCase().includes("west india") ? "west india"
      : q17.toLowerCase().includes("south india") ? "south india"
      : q17.toLowerCase().includes("east india") ? "east india"
      : q17.toLowerCase().includes("north-east") ? "north-east india"
      : q17.toLowerCase().includes("central") ? "central india"
      : ""

    // Parse study preference from Q18 answer
    const studyPref = q18.includes("anywhere") ? "anywhere"
      : q18.includes("nearby") ? "nearby_states"
      : q18.includes("home state") || q18.includes("home city") ? "home_state"
      : "anywhere"

    const modelInput = {
      version: "stream-selection-v2",
      class_level: answers[13] || "class-10",
      education_duration: q11,
      learning_style: q12,
      recommended_stream: recommendedStream,
      stream_confidence: streamConfidence,
      science_score: Math.round(scienceScore),
      commerce_score: Math.round(commerceScore),
      arts_score: Math.round(artsScore),
      math_aptitude: answers[1],
      science_aptitude: answers[2],
      language_aptitude: answers[3],
      reasoning_ability: answers[4],
      career_vision: answers[7],
      career_priority: answers[8],
      overall_strength: answers[14],
      defense_interest: q15,
      work_environment: q16,
      home_region: homeRegion,
      study_preference: studyPref,
      family_income: q19,
      location_preference: studyPref === "home_state" ? "hometown" : "all-india",
    }

    try {
      const response = await fetch(`${BACKEND_URL}/quiz`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          user_id: user.uid,
          answers: answers,
          data: modelInput,
          version: "stream-selection-v1",
        }),
      })

      if (response.ok) {
        setQuizCompleted(true)
        localStorage.setItem("quizCompleted", "true")
        localStorage.setItem("quizAnswers", JSON.stringify(answers))
        localStorage.setItem("quizModelInput", JSON.stringify(modelInput))
        localStorage.setItem("quizVersion", "stream-selection-v1")
        localStorage.setItem("recommendedStream", recommendedStream)
        localStorage.removeItem("quizAnswersDraft")
      } else {
        throw new Error("Failed to submit quiz to backend")
      }
    } catch (error) {
      console.error("Error submitting quiz:", error)
      setSubmitError("Could not submit quiz right now. Please check backend connection and try again.")
    } finally {
      setIsSubmitting(false)
    }
  }

  const progress = ((currentQuestion + 1) / quizQuestions.length) * 100
  const currentQ = quizQuestions[currentQuestion]
  const isLastQuestion = currentQuestion === quizQuestions.length - 1
  const hasAnswer = answers[currentQ.id]

  if (quizCompleted) {
    return (
      <div className="min-h-screen bg-background">
        <Navigation />
        <div className="page-shell max-w-3xl">
          <Card className="text-center surface-card">
            <CardHeader>
              <div className="flex justify-center mb-4">
                <CheckCircle className="w-16 h-16 text-primary" />
              </div>
              <CardTitle className="text-2xl">Quiz Completed!</CardTitle>
              <CardDescription>
                Thank you for completing the stream selection quiz. Your responses have been analyzed to recommend the best stream for you.
              </CardDescription>
            </CardHeader>
            <CardContent className="space-y-4">
              <p className="text-foreground font-bold">
                Based on your aptitude, interests, and career goals, we'll recommend Science, Commerce, or Arts stream along with degree options.
              </p>
              <div className="flex flex-col sm:flex-row gap-3 justify-center">
                <Button onClick={() => router.push("/recommendations")} className="flex items-center space-x-2">
                  <BookOpen className="w-4 h-4" />
                  <span>View Recommendations</span>
                </Button>
                <Button variant="outline" onClick={() => router.push("/dashboard")}>
                  Back to Dashboard
                </Button>
              </div>
            </CardContent>
          </Card>
        </div>
      </div>
    )
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 via-white to-blue-100">
      <Navigation />
      <div className="max-w-2xl mx-auto px-4 py-8">
        {/* Section Header */}
        <div className="mb-10">
          <h1 className="text-4xl font-bold text-blue-950 mb-3">Stream Selection Quiz</h1>
          <p className="text-blue-700">
            Choose the right stream for your future - Science, Commerce, or Arts. Answer honestly based on your aptitude, interests, and career goals.
          </p>
        </div>

        {/* Progress */}
        <div className="mb-10">
          <div className="flex justify-between items-center mb-3">
            <span className="text-sm font-semibold text-blue-800">
              Question {currentQuestion + 1} of {quizQuestions.length}
            </span>
            <span className="text-sm font-semibold text-blue-600">{Math.round(progress)}%</span>
          </div>
          <div className="w-full bg-blue-100 rounded-full h-2.5 overflow-hidden">
            <div 
              className="bg-gradient-to-r from-blue-500 to-blue-600 h-full rounded-full transition-all duration-300"
              style={{ width: `${progress}%` }}
            ></div>
          </div>
        </div>

        {/* Section Name */}
        <div className="mb-6">
          <div className="inline-block bg-blue-100 text-blue-700 px-4 py-2 rounded-full text-sm font-semibold">
            Section: {currentQ.section}
          </div>
        </div>

        {/* Question Card */}
        <Card className="rounded-3xl shadow-lg border-blue-100 mb-8 overflow-hidden bg-white/95">
          <CardContent className="p-10">
            <h2 className="text-2xl font-bold text-blue-950 mb-8">{currentQ.question}</h2>
            
            <RadioGroup value={answers[currentQ.id] || ""} onValueChange={handleAnswerChange} className="space-y-3">
              {currentQ.options.map((option, index) => (
                <label 
                  key={index} 
                  className="flex items-center p-4 rounded-xl border-2 border-blue-100 hover:border-blue-400 hover:bg-blue-50 cursor-pointer transition-all group"
                >
                  <RadioGroupItem value={option} id={`option-${index}`} className="flex-shrink-0" />
                  <span className="ml-4 text-lg text-blue-800 group-hover:text-blue-950 font-medium">
                    {option}
                  </span>
                </label>
              ))}
            </RadioGroup>
          </CardContent>
        </Card>

        {/* Navigation Buttons */}
        <div className="flex justify-between items-center gap-4">
          <Button 
            onClick={handlePrevious} 
            disabled={currentQuestion === 0}
            variant="outline"
            className="h-12 px-6 border-blue-200 text-blue-800 hover:bg-blue-50 rounded-xl font-semibold transition disabled:opacity-50"
          >
            ← Previous
          </Button>

          <div className="flex space-x-3">
            {isLastQuestion ? (
              <Button
                onClick={handleSubmit}
                disabled={!hasAnswer || isSubmitting}
                className="h-12 px-8 bg-green-600 hover:bg-green-700 text-white rounded-xl font-semibold transition flex items-center space-x-2 disabled:opacity-50"
              >
                {isSubmitting ? (
                  <>
                    <div className="animate-spin rounded-full h-4 w-4 border-b-2 border-white"></div>
                    <span>Submitting...</span>
                  </>
                ) : (
                  <>
                    <CheckCircle className="w-5 h-5" />
                    <span>Submit</span>
                  </>
                )}
              </Button>
            ) : (
              <Button 
                onClick={handleNext} 
                disabled={!hasAnswer}
                className="h-12 px-8 bg-blue-600 hover:bg-blue-700 text-white rounded-xl font-semibold transition disabled:opacity-50"
              >
                Next →
              </Button>
            )}
          </div>
        </div>

        {submitError && (
          <div className="mt-6 p-4 bg-red-50 border border-red-200 rounded-xl text-red-700 text-sm font-medium">
            {submitError}
          </div>
        )}
      </div>
    </div>
  )
}
