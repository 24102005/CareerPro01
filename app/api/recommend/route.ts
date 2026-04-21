import { type NextRequest, NextResponse } from "next/server"

type StreamKey = "technology" | "healthcare" | "commerce" | "humanities"

const aptitudeQuestionIds = new Set([1, 2, 6, 7])
const interestQuestionIds = new Set([3, 4, 5, 8, 9, 10])

const streamCatalog: Record<
  StreamKey,
  {
    stream: string
    careers: Array<{
      title: string
      description: string
      matchPercentage: number
      skills: string[]
      averageSalary: string
      growthRate: string
      icon: string
    }>
    courses: Array<{
      name: string
      duration: string
      level: string
      description: string
    }>
  }
> = {
  technology: {
    stream: "Technology & Engineering",
    careers: [
      {
        title: "Software Developer",
        description: "Build web, mobile, and enterprise applications for public and private sectors.",
        matchPercentage: 92,
        skills: ["Programming", "Problem Solving", "Databases"],
        averageSalary: "₹4.5 - 8 LPA",
        growthRate: "15% annually",
        icon: "code",
      },
      {
        title: "Data Analyst",
        description: "Transform data into insights to support planning and policy decisions.",
        matchPercentage: 87,
        skills: ["Statistics", "Excel/SQL", "Visualization"],
        averageSalary: "₹4 - 7 LPA",
        growthRate: "14% annually",
        icon: "brain",
      },
      {
        title: "Civil Engineer",
        description: "Contribute to infrastructure planning and execution projects.",
        matchPercentage: 84,
        skills: ["Design", "Project Management", "AutoCAD"],
        averageSalary: "₹3.5 - 6 LPA",
        growthRate: "12% annually",
        icon: "calculator",
      },
    ],
    courses: [
      {
        name: "B.Tech Computer Science",
        duration: "4 years",
        level: "Undergraduate",
        description: "Core computing, software engineering, and AI fundamentals.",
      },
      {
        name: "B.Tech Civil Engineering",
        duration: "4 years",
        level: "Undergraduate",
        description: "Infrastructure design, surveying, and construction systems.",
      },
      {
        name: "Bachelor of Computer Applications (BCA)",
        duration: "3 years",
        level: "Undergraduate",
        description: "Application development, software tools, and IT fundamentals.",
      },
    ],
  },
  healthcare: {
    stream: "Medical & Healthcare",
    careers: [
      {
        title: "Doctor (MBBS)",
        description: "Clinical practice and patient care through public or private healthcare systems.",
        matchPercentage: 91,
        skills: ["Biology", "Clinical Reasoning", "Communication"],
        averageSalary: "₹8 - 15 LPA",
        growthRate: "11% annually",
        icon: "heart",
      },
      {
        title: "Public Health Officer",
        description: "Plan health programs and improve community health outcomes.",
        matchPercentage: 86,
        skills: ["Epidemiology", "Policy", "Data Analysis"],
        averageSalary: "₹5 - 9 LPA",
        growthRate: "10% annually",
        icon: "users",
      },
      {
        title: "Medical Laboratory Specialist",
        description: "Support diagnosis and research through laboratory testing.",
        matchPercentage: 82,
        skills: ["Biochemistry", "Lab Techniques", "Quality Control"],
        averageSalary: "₹3.5 - 6.5 LPA",
        growthRate: "9% annually",
        icon: "calculator",
      },
    ],
    courses: [
      {
        name: "MBBS",
        duration: "5.5 years",
        level: "Undergraduate",
        description: "Medical degree with internship and clinical training.",
      },
      {
        name: "B.Sc. Nursing",
        duration: "4 years",
        level: "Undergraduate",
        description: "Patient care, community health, and nursing practice.",
      },
      {
        name: "BMLT",
        duration: "3 years",
        level: "Undergraduate",
        description: "Laboratory diagnostics and healthcare support systems.",
      },
    ],
  },
  commerce: {
    stream: "Commerce & Management",
    careers: [
      {
        title: "Business Analyst",
        description: "Optimize business operations with data-backed decisions.",
        matchPercentage: 89,
        skills: ["Analysis", "Communication", "Strategy"],
        averageSalary: "₹5 - 10 LPA",
        growthRate: "13% annually",
        icon: "users",
      },
      {
        title: "Financial Analyst",
        description: "Support budgeting, investment, and financial planning.",
        matchPercentage: 85,
        skills: ["Accounting", "Financial Modeling", "Reporting"],
        averageSalary: "₹4.5 - 8 LPA",
        growthRate: "10% annually",
        icon: "calculator",
      },
      {
        title: "Marketing Specialist",
        description: "Build campaigns and outreach plans for organizations.",
        matchPercentage: 81,
        skills: ["Branding", "Digital Marketing", "Content"],
        averageSalary: "₹4 - 7 LPA",
        growthRate: "12% annually",
        icon: "palette",
      },
    ],
    courses: [
      {
        name: "B.Com",
        duration: "3 years",
        level: "Undergraduate",
        description: "Accounting, economics, taxation, and business law.",
      },
      {
        name: "BBA",
        duration: "3 years",
        level: "Undergraduate",
        description: "Management, operations, leadership, and entrepreneurship.",
      },
      {
        name: "Integrated MBA",
        duration: "5 years",
        level: "Integrated",
        description: "Undergraduate + postgraduate management track.",
      },
    ],
  },
  humanities: {
    stream: "Humanities & Social Sciences",
    careers: [
      {
        title: "Civil Services Aspirant",
        description: "Prepare for administrative and public service roles.",
        matchPercentage: 88,
        skills: ["Critical Thinking", "Current Affairs", "Writing"],
        averageSalary: "As per government pay scales",
        growthRate: "Stable",
        icon: "users",
      },
      {
        title: "Content & Communication Specialist",
        description: "Create educational and organizational communication content.",
        matchPercentage: 84,
        skills: ["Writing", "Research", "Storytelling"],
        averageSalary: "₹3.5 - 6.5 LPA",
        growthRate: "9% annually",
        icon: "palette",
      },
      {
        title: "School Counselor",
        description: "Support students with academic and career planning.",
        matchPercentage: 80,
        skills: ["Empathy", "Guidance", "Communication"],
        averageSalary: "₹3 - 6 LPA",
        growthRate: "8% annually",
        icon: "heart",
      },
    ],
    courses: [
      {
        name: "B.A. (Psychology)",
        duration: "3 years",
        level: "Undergraduate",
        description: "Behavior, counseling foundations, and mental health basics.",
      },
      {
        name: "B.A. (Political Science)",
        duration: "3 years",
        level: "Undergraduate",
        description: "Governance, public policy, and administration studies.",
      },
      {
        name: "B.A. (English)",
        duration: "3 years",
        level: "Undergraduate",
        description: "Language, communication, and analytical writing.",
      },
    ],
  },
}

function scoreAnswer(answer: string): number {
  const normalized = answer.toLowerCase()

  if (
    normalized.includes("strongly agree") ||
    normalized.includes("very comfortable") ||
    normalized.includes("very interested") ||
    normalized.includes("love")
  ) {
    return 5
  }
  if (
    normalized.includes("agree") ||
    normalized.includes("comfortable") ||
    normalized.includes("interested") ||
    normalized.includes("enjoy")
  ) {
    return 4
  }
  if (normalized.includes("neutral") || normalized.includes("no preference") || normalized.includes("somewhat")) {
    return 3
  }
  if (normalized.includes("disagree") || normalized.includes("not very") || normalized.includes("not much")) {
    return 2
  }
  return 1
}

function pickStream(aptitudeAvg: number, interestAvg: number, answers: Record<string, string>): StreamKey {
  const combined = (aptitudeAvg + interestAvg) / 2
  const joined = Object.values(answers).join(" ").toLowerCase()

  if (joined.includes("business") || joined.includes("entrepreneur")) return "commerce"
  if (joined.includes("helping others") || joined.includes("science")) return "healthcare"
  if (combined >= 4) return "technology"
  if (combined >= 3.25) return "commerce"
  if (interestAvg >= aptitudeAvg) return "humanities"
  return "technology"
}

export async function POST(request: NextRequest) {
  try {
    const body = await request.json()
    const { userId, quizAnswers = {} } = body as {
      userId: string
      quizAnswers: Record<string, string>
    }

    await new Promise((resolve) => setTimeout(resolve, 800))

    const entries = Object.entries(quizAnswers)
    const aptitudeScores: number[] = []
    const interestScores: number[] = []

    for (const [questionIdRaw, answer] of entries) {
      const questionId = Number(questionIdRaw)
      const score = scoreAnswer(answer)

      if (aptitudeQuestionIds.has(questionId)) aptitudeScores.push(score)
      if (interestQuestionIds.has(questionId)) interestScores.push(score)
    }

    const aptitudeAvg = aptitudeScores.length
      ? aptitudeScores.reduce((sum, score) => sum + score, 0) / aptitudeScores.length
      : 3
    const interestAvg = interestScores.length
      ? interestScores.reduce((sum, score) => sum + score, 0) / interestScores.length
      : 3

    const streamKey = pickStream(aptitudeAvg, interestAvg, quizAnswers)
    const streamData = streamCatalog[streamKey]
    const confidence = Math.max(72, Math.min(95, Math.round(((aptitudeAvg + interestAvg) / 10) * 100)))

    const response = {
      stream: streamData.stream,
      confidence,
      careers: streamData.careers,
      courses: streamData.courses,
      scores: {
        aptitude: Number(aptitudeAvg.toFixed(2)),
        interest: Number(interestAvg.toFixed(2)),
      },
      generatedFor: userId,
      generatedAt: new Date().toISOString(),
    }

    console.log("AI Recommendations generated for user:", userId)

    return NextResponse.json(response, { status: 200 })
  } catch (error) {
    console.error("Error generating recommendations:", error)
    return NextResponse.json({ error: "Failed to generate recommendations" }, { status: 500 })
  }
}
