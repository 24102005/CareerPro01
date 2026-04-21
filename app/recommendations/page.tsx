"use client"

import { useEffect, useMemo, useRef, useState } from "react"
import { useRouter, useSearchParams } from "next/navigation"
import { Button } from "@/components/ui/button"
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { Badge } from "@/components/ui/badge"
import { useAuth } from "@/hooks/use-auth"
import { Navigation } from "@/components/navigation"
import { useLanguage } from "@/hooks/use-language"
import { getBackendUrl } from "@/lib/api-config"
import {
  Brain,
  TrendingUp,
  RefreshCw,
  Code,
  Palette,
  Calculator,
  Heart,
  Users,
  Clock,
  MapPin,
  Loader2,
  Building2,
  Star,
  Shield,
  GraduationCap,
  BookOpen,
} from "lucide-react"

interface Career {
  title: string
  description: string
  matchPercentage: number
  skills: string[]
  averageSalary: string
  growthRate: string
  icon: string
}

interface Course {
  name: string
  duration: string
  level: string
  description: string
}

interface RecommendationData {
  stream: string
  confidence: number
  careers: Career[]
  courses: Course[]
}

interface College {
  id?: string
  name: string
  location: string
  state?: string
  region?: string
  courses: string[]
  facilities?: string[]
  rating?: number
  fees?: string
  website?: string
  type?: string
  fee_range?: string
  annual_fees?: string
  scholarship_available?: boolean
  specialties?: string[]
}

const iconMap: Record<string, any> = {
  code: Code,
  palette: Palette,
  calculator: Calculator,
  heart: Heart,
  users: Users,
  brain: Brain,
  shield: Shield,
  graduation: GraduationCap,
  book: BookOpen,
}

export default function RecommendationsPage() {
  const BACKEND_URL = getBackendUrl()
  const { user, loading } = useAuth()
  const { t } = useLanguage()
  const router = useRouter()
  const searchParams = useSearchParams()
  const courseParam = searchParams.get("course")

  const [recommendations, setRecommendations] = useState<RecommendationData | null>(null)
  const [recommendedColleges, setRecommendedColleges] = useState<College[]>([])
  const [courseColleges, setCourseColleges] = useState<College[]>([])
  const [selectedCourse, setSelectedCourse] = useState<string>(courseParam || "")
  const [isLoading, setIsLoading] = useState(true)
  const [isLoadingColleges, setIsLoadingColleges] = useState(false)
  const [error, setError] = useState("")
  const [isCacheError, setIsCacheError] = useState(false)
  const courseCollegesSectionRef = useRef<HTMLElement>(null)

  useEffect(() => {
    if (!loading && !user) {
      router.push("/auth")
    }
  }, [loading, user, router])

  useEffect(() => {
    if (user) {
      fetchRecommendations()
    }
  }, [user])

  useEffect(() => {
    if (courseParam) {
      setSelectedCourse(courseParam)
      fetchColleges(courseParam)
    }
  }, [courseParam])

  const fetchRecommendations = async () => {
    setIsLoading(true)
    setError("")

    try {
      const storedAnswers = localStorage.getItem("quizAnswers")
      const storedModelInput = localStorage.getItem("quizModelInput")
      if (!storedAnswers) {
        router.push("/quiz")
        return
      }

      const parsedAnswers = JSON.parse(storedAnswers)
      const parsedModelInput = storedModelInput ? JSON.parse(storedModelInput) : null

      // Require v2 fields (location_preference added in quiz v2)
      if (!parsedModelInput || !parsedModelInput.location_preference) {
        console.warn("Old quiz data detected. Clearing cache.")
        localStorage.removeItem("quizAnswers")
        localStorage.removeItem("quizModelInput")
        localStorage.removeItem("quizCompleted")
        setError(
          "Your quiz data is outdated. Please retake the improved quiz to get personalised college suggestions based on your location and family income!"
        )
        setIsCacheError(true)
        return
      }

      const response = await fetch(`${BACKEND_URL}/recommend`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          user_id: user?.uid,
          answers: parsedAnswers,
          data: parsedModelInput,
        }),
      })

      if (!response.ok) {
        throw new Error("Failed to fetch recommendations")
      }

      const data: { predicted_stream: string; courses: string[]; career_paths: string[] } =
        await response.json()

      // Build college query params from stored profile
      const collegePreference = parsedModelInput.location_preference || "anywhere"
      const familyIncome = parsedModelInput.family_income || ""
      const homeRegion = parsedModelInput.home_region || ""
      const studyPref = parsedModelInput.study_preference || "anywhere"

      // Strip " Stream" suffix so "Arts Stream" → "Arts"
      const cleanStream = data.predicted_stream.replace(/ Stream$/i, "").trim()

      const collegesRes = await fetch(
        `${BACKEND_URL}/colleges/recommended` +
          `?stream=${encodeURIComponent(cleanStream)}` +
          `&location_preference=${collegePreference}` +
          `&family_income=${encodeURIComponent(familyIncome)}` +
          `&home_region=${encodeURIComponent(homeRegion)}` +
          `&study_preference=${studyPref}`
      )
      const collegeData = collegesRes.ok ? await collegesRes.json() : { colleges: [] }
      const colleges: College[] = collegeData.colleges || []

      // ── helpers ────────────────────────────────────────────────────────────
      const pickIcon = (title: string) => {
        const t = title.toLowerCase()
        if (
          t.includes("army") || t.includes("navy") || t.includes("air force") ||
          t.includes("police") || t.includes("ips") || t.includes("nda") ||
          t.includes("crpf") || t.includes("bsf") || t.includes("cisf") ||
          t.includes("agniveer") || t.includes("coast guard") || t.includes("merchant navy")
        ) return "shield"
        if (t.includes("doctor") || t.includes("medical") || t.includes("nurse") || t.includes("health")) return "heart"
        if (
          t.includes("software") || t.includes("developer") || t.includes("tech") ||
          t.includes("data") || t.includes("ai") || t.includes("cyber") ||
          t.includes("quantum") || t.includes("blockchain") || t.includes("robotics")
        ) return "code"
        if (
          t.includes("design") || t.includes("artist") || t.includes("writer") ||
          t.includes("content") || t.includes("journalist") || t.includes("filmmaker")
        ) return "palette"
        if (
          t.includes("ca") || t.includes("account") || t.includes("finance") ||
          t.includes("actuarial") || t.includes("quant") || t.includes("banker") ||
          t.includes("forensic account")
        ) return "calculator"
        if (t.includes("teacher") || t.includes("professor") || t.includes("educator") || t.includes("counselor")) return "graduation"
        if (
          t.includes("ias") || t.includes("civil") || t.includes("government") ||
          t.includes("upsc") || t.includes("lawyer") || t.includes("patent") ||
          t.includes("policy") || t.includes("urban planner")
        ) return "book"
        if (
          t.includes("manager") || t.includes("hr") || t.includes("business") ||
          t.includes("consultant") || t.includes("entrepreneur") || t.includes("sports psychologist")
        ) return "users"
        return "brain"
      }

      const getSalary = (title: string) => {
        const t = title.toLowerCase()
        if (t.includes("actuarial") || t.includes("quant")) return "₹8 - 50 LPA"
        if (t.includes("pilot") || t.includes("merchant navy")) return "₹15 - 60 LPA"
        if (
          t.includes("quantum") || t.includes("blockchain") || t.includes("patent attorney")
        ) return "₹8 - 35 LPA"
        if (t.includes("ias") || t.includes("ips") || t.includes("doctor") || t.includes("ca") || t.includes("investment bank")) return "₹8 - 25 LPA"
        if (
          t.includes("army officer") || t.includes("navy officer") || t.includes("air force officer") ||
          t.includes("software") || t.includes("data") || t.includes("ai") || t.includes("cyber") ||
          t.includes("robotics") || t.includes("space") || t.includes("forensic scientist")
        ) return "₹6 - 20 LPA"
        if (t.includes("lawyer") || t.includes("manager") || t.includes("consultant") || t.includes("banker") || t.includes("esg")) return "₹4 - 15 LPA"
        if (t.includes("police") || t.includes("crpf") || t.includes("bsf") || t.includes("cisf") || t.includes("teacher") || t.includes("designer")) return "₹3 - 10 LPA"
        if (t.includes("agniveer")) return "₹2.5 - 6 LPA"
        return "₹4 - 12 LPA"
      }

      const getGrowth = (title: string) => {
        const t = title.toLowerCase()
        if (t.includes("quantum") || t.includes("blockchain")) return "40-60% projected"
        if (t.includes("actuarial") || t.includes("quant") || t.includes("esg") || t.includes("patent")) return "25-35% annually"
        if (t.includes("nda") || t.includes("army") || t.includes("navy") || t.includes("air force") || t.includes("ias") || t.includes("ips")) return "Stable + Promotions"
        if (t.includes("software") || t.includes("data") || t.includes("ai") || t.includes("cyber") || t.includes("robotics")) return "20-25% annually"
        if (t.includes("doctor") || t.includes("ca") || t.includes("pilot")) return "10-15% annually"
        return "8-12% annually"
      }

      const getSkills = (title: string): string[] => {
        const t = title.toLowerCase()
        if (t.includes("army") || t.includes("navy") || t.includes("air force") || t.includes("nda")) return ["Leadership", "Physical Fitness", "Discipline", "Strategy"]
        if (t.includes("police") || t.includes("ips") || t.includes("crpf") || t.includes("bsf")) return ["Law Enforcement", "Investigation", "Physical Fitness", "Communication"]
        if (t.includes("ias") || t.includes("civil services") || t.includes("upsc")) return ["Administration", "Decision Making", "Ethics", "Current Affairs"]
        if (t.includes("actuarial")) return ["Statistics", "Risk Modeling", "Mathematics", "Financial Theory"]
        if (t.includes("quant")) return ["Stochastic Calculus", "Python/R", "Derivatives", "Linear Algebra"]
        if (t.includes("quantum")) return ["Quantum Mechanics", "Linear Algebra", "Python (Qiskit)", "Physics"]
        if (t.includes("blockchain")) return ["Solidity", "Smart Contracts", "Cryptography", "Ethereum"]
        if (t.includes("robotics")) return ["Mechatronics", "Python/C++", "Control Systems", "AI"]
        if (t.includes("pilot")) return ["Navigation", "Situational Awareness", "Communication", "Decision Making"]
        if (t.includes("software") || t.includes("developer")) return ["Programming", "System Design", "Problem Solving"]
        if (t.includes("data") || t.includes("analyst")) return ["Statistics", "Python/R", "Visualization"]
        if (t.includes("doctor") || t.includes("medical")) return ["Clinical Knowledge", "Patient Care", "Decision Making"]
        if (t.includes("ca") || t.includes("account")) return ["Taxation", "Financial Analysis", "Auditing"]
        if (t.includes("teacher") || t.includes("educator")) return ["Communication", "Subject Knowledge", "Mentorship"]
        if (t.includes("design") || t.includes("ux")) return ["Adobe Suite", "Creativity", "Visual Communication"]
        if (t.includes("content") || t.includes("writer")) return ["Writing", "SEO", "Creativity"]
        return ["Domain Knowledge", "Communication", "Problem Solving"]
      }
      // ── end helpers ─────────────────────────────────────────────────────────

      const mappedRecommendations: RecommendationData = {
        stream: data.predicted_stream,
        confidence: 86,
        courses: data.courses.map((courseName) => ({
          name: courseName,
          duration:
            courseName.toLowerCase().includes("mbbs") ? "5.5 years"
            : courseName.toLowerCase().includes("integrated") || courseName.toLowerCase().includes("5 year") ? "5 years"
            : courseName.toLowerCase().includes("b.tech") || courseName.toLowerCase().includes("bba") ? "4 years"
            : courseName.toLowerCase().includes("diploma") ? "1-2 years"
            : "3-4 years",
          level:
            courseName.toLowerCase().includes("mba") ||
            courseName.toLowerCase().includes("m.tech") ||
            courseName.toLowerCase().includes("m.sc")
              ? "Postgraduate"
              : "Undergraduate",
          description: `Recommended based on your profile for ${data.predicted_stream} stream.`,
        })),
        careers: data.career_paths.map((careerName, index) => ({
          title: careerName,
          description: `Career path aligned with your ${data.predicted_stream} strengths and interests.`,
          matchPercentage: Math.max(75, 95 - index * 3),
          skills: getSkills(careerName),
          averageSalary: getSalary(careerName),
          growthRate: getGrowth(careerName),
          icon: pickIcon(careerName),
        })),
      }

      setRecommendations(mappedRecommendations)
      setRecommendedColleges(colleges)
    } catch (fetchError) {
      console.error("Recommendation fetch error:", fetchError)
      setError("Unable to generate recommendations right now. Please try again.")
    } finally {
      setIsLoading(false)
    }
  }

  const fetchColleges = async (courseName: string) => {
    setIsLoadingColleges(true)
    setCourseColleges([])
    // Scroll to section after a tick so the section has rendered
    setTimeout(() => {
      courseCollegesSectionRef.current?.scrollIntoView({ behavior: "smooth", block: "start" })
    }, 100)
    try {
      const storedModelInput = localStorage.getItem("quizModelInput")
      const parsedModelInput = storedModelInput ? JSON.parse(storedModelInput) : {}

      const collegePreference = parsedModelInput.location_preference || "anywhere"
      const familyIncome = parsedModelInput.family_income || ""
      const homeRegion = parsedModelInput.home_region || ""
      const studyPref = parsedModelInput.study_preference || "anywhere"

      const streamForColleges =
        recommendations?.stream ||
        localStorage.getItem("recommendedStream") ||
        parsedModelInput.recommended_stream ||
        "Science"

      const cleanStream = streamForColleges.replace(/ Stream$/i, "").trim()

      const response = await fetch(
        `${BACKEND_URL}/colleges/recommended` +
          `?stream=${encodeURIComponent(cleanStream)}` +
          `&location_preference=${collegePreference}` +
          `&family_income=${encodeURIComponent(familyIncome)}` +
          `&home_region=${encodeURIComponent(homeRegion)}` +
          `&study_preference=${studyPref}` +
          `&course=${encodeURIComponent(courseName)}`
      )
      if (!response.ok) throw new Error("Failed to load colleges")
      const data = await response.json()
      const fetched: College[] = data.colleges || []
      setCourseColleges(fetched)
      // Scroll again once data has rendered
      setTimeout(() => {
        courseCollegesSectionRef.current?.scrollIntoView({ behavior: "smooth", block: "start" })
      }, 300)
    } catch (fetchError) {
      console.error("College fetch error:", fetchError)
      setCourseColleges([])
    } finally {
      setIsLoadingColleges(false)
    }
  }


  const highlightedCourse = useMemo(
    () => selectedCourse || courseParam || "",
    [selectedCourse, courseParam]
  )

  // ── Loading screen ──────────────────────────────────────────────────────────
  if (loading || isLoading) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-blue-50 via-white to-blue-100">
        <Navigation />
        <div className="page-shell">
          <div className="flex items-center justify-center min-h-[400px]">
            <div className="text-center">
              <Loader2 className="h-12 w-12 animate-spin text-primary mx-auto mb-4" />
              <p className="text-blue-700">Generating your personalized recommendations...</p>
            </div>
          </div>
        </div>
      </div>
    )
  }

  if (!user) return null

  // ── Error screen ────────────────────────────────────────────────────────────
  if (error) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-blue-50 via-white to-blue-100">
        <Navigation />
        <div className="page-shell">
          <Card className="text-center surface-card border-blue-100 bg-white/95">
            <CardHeader>
              <CardTitle className="text-red-600">Unable to Load Recommendations</CardTitle>
            </CardHeader>
            <CardContent className="pt-6 space-y-4">
              <p className="text-destructive">{error}</p>
              <div className="flex gap-3 justify-center">
                {isCacheError ? (
                  <Button
                    onClick={() => { setError(""); setIsCacheError(false); router.push("/quiz") }}
                    className="gap-2 bg-blue-600 hover:bg-blue-700"
                  >
                    <RefreshCw className="w-4 h-4" />
                    Retake Quiz
                  </Button>
                ) : (
                  <>
                    <Button onClick={fetchRecommendations} className="gap-2">
                      <RefreshCw className="w-4 h-4" />
                      Retry
                    </Button>
                    <Button onClick={() => router.push("/quiz")} variant="outline">
                      Go to Quiz
                    </Button>
                  </>
                )}
              </div>
            </CardContent>
          </Card>
        </div>
      </div>
    )
  }

  if (!recommendations) return null

  // ── College card (reusable JSX helper) ───────────────────────────────────
  const CollegeCard = ({ college }: { college: College }) => (
    <Card className="surface-card hover:shadow-lg transition-shadow">
      <CardHeader>
        <div className="flex items-start justify-between gap-2">
          <div className="flex-1">
            <CardTitle className="text-lg flex items-center gap-2">
              <Building2 className="w-5 h-5 text-primary flex-shrink-0" />
              <span className="line-clamp-2">{college.name}</span>
            </CardTitle>
            <CardDescription className="flex items-center gap-1 mt-1">
              <MapPin className="w-4 h-4 flex-shrink-0" />
              {college.location}
            </CardDescription>
          </div>
          <div className="flex flex-col items-end gap-1">
            {typeof college.rating === "number" && (
              <Badge variant="outline" className="gap-1 flex-shrink-0">
                <Star className="w-3 h-3" />
                {college.rating}
              </Badge>
            )}
            {college.type && (
              <Badge variant="secondary" className="text-xs">{college.type}</Badge>
            )}
          </div>
        </div>
      </CardHeader>
      <CardContent className="space-y-3">
        {college.annual_fees && (
          <div className="flex items-center justify-between text-sm">
            <span className="text-muted-foreground">Annual Fees:</span>
            <span className="font-semibold text-green-700 dark:text-green-400">
              {college.annual_fees}
            </span>
          </div>
        )}
        {college.scholarship_available && (
          <Badge className="bg-yellow-100 text-yellow-800 dark:bg-yellow-900 dark:text-yellow-200 text-xs">
            🎓 Scholarships Available
          </Badge>
        )}
        {(college.specialties || college.courses) &&
          (college.specialties || college.courses).length > 0 && (
            <div>
              <p className="text-xs font-medium text-foreground mb-2">Specialties / Courses</p>
              <div className="flex flex-wrap gap-1">
                {(college.specialties || college.courses).slice(0, 4).map((item) => (
                  <Badge key={item} variant="secondary" className="text-xs">
                    {item}
                  </Badge>
                ))}
              </div>
            </div>
          )}
      </CardContent>
    </Card>
  )

  // ── Main recommendations UI ─────────────────────────────────────────────────
  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 via-white to-blue-100">
      <Navigation />
      <div className="page-shell space-y-8">
        {/* Header */}
        <div className="flex items-center justify-between">
          <div>
            <div className="flex items-center space-x-3 mb-3">
              <Brain className="w-8 h-8 text-primary" />
              <h1 className="text-3xl font-bold text-foreground">Career Recommendations</h1>
            </div>
            <p className="text-foreground font-bold">
              AI-powered suggestions based on your aptitude quiz responses.
            </p>
          </div>
          <Button
            onClick={() => router.push("/quiz")}
            variant="outline"
            className="gap-2 whitespace-nowrap"
          >
            <RefreshCw className="w-4 h-4" />
            Retake Quiz
          </Button>
        </div>

        {/* Suggested Stream */}
        <Card className="surface-card border-primary/20">
          <CardHeader>
            <CardTitle className="flex items-center gap-2">
              <TrendingUp className="w-5 h-5 text-primary" />
              Suggested Stream
            </CardTitle>
            <CardDescription>
              Best-matched stream from your aptitude and interest profile.
            </CardDescription>
          </CardHeader>
          <CardContent className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-3">
            <Badge variant="secondary" className="text-base px-4 py-2 w-fit">
              {recommendations.stream}
            </Badge>
            <Badge variant="outline" className="w-fit">
              Confidence: {recommendations.confidence}%
            </Badge>
          </CardContent>
        </Card>

        {/* Career Paths */}
        <section>
          <h2 className="text-2xl font-semibold mb-4">Recommended Career Paths</h2>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-5">
            {recommendations.careers.map((career) => {
              const CareerIcon = iconMap[career.icon] || Brain
              return (
                <Card key={career.title} className="surface-card hover:shadow-lg transition-shadow">
                  <CardHeader>
                    <div className="flex items-center justify-between mb-2">
                      <CareerIcon className="w-7 h-7 text-primary" />
                      <Badge variant="outline">{career.matchPercentage}% match</Badge>
                    </div>
                    <CardTitle className="text-lg">{career.title}</CardTitle>
                    <CardDescription>{career.description}</CardDescription>
                  </CardHeader>
                  <CardContent className="space-y-4">
                    <div className="flex flex-wrap gap-1">
                      {career.skills.map((skill) => (
                        <Badge key={skill} variant="secondary" className="text-xs">
                          {skill}
                        </Badge>
                      ))}
                    </div>
                    <div className="grid grid-cols-2 gap-3 text-sm">
                      <div>
                        <p className="font-medium text-foreground">Avg Salary</p>
                        <p className="text-foreground font-bold">{career.averageSalary}</p>
                      </div>
                      <div>
                        <p className="font-medium text-foreground">Growth</p>
                        <p className="text-foreground font-bold">{career.growthRate}</p>
                      </div>
                    </div>
                  </CardContent>
                </Card>
              )
            })}
          </div>
        </section>

        {/* Recommended Courses */}
        <section>
          <h2 className="text-2xl font-semibold mb-4">Recommended Courses</h2>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-5">
            {recommendations.courses.map((course) => (
              <Card key={course.name} className="surface-card">
                <CardHeader>
                  <div className="flex items-center justify-between gap-2">
                    <CardTitle className="text-lg">{course.name}</CardTitle>
                    <Badge variant="outline">{course.level}</Badge>
                  </div>
                  <CardDescription>{course.description}</CardDescription>
                </CardHeader>
                <CardContent className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-3">
                  <p className="text-sm text-foreground font-bold flex items-center gap-1">
                    <Clock className="w-4 h-4" />
                    Duration: {course.duration}
                  </p>
                  <Button
                    variant="outline"
                    size="sm"
                    onClick={() => {
                      setSelectedCourse(course.name)
                      fetchColleges(course.name)
                    }}
                  >
                    View Colleges
                  </Button>
                </CardContent>
              </Card>
            ))}
          </div>
          <div className="mt-4">
            <Button variant="ghost" onClick={() => router.push("/college-recommendations")}>
              Open Full College Recommendation Page
            </Button>
          </div>
        </section>

        {/* Top Colleges — always visible */}
        <section>
          <div className="flex items-center gap-2 mb-4">
            <Building2 className="w-6 h-6 text-primary" />
            <h2 className="text-2xl font-semibold">Top Colleges for You</h2>
          </div>
          <p className="text-foreground font-bold mb-6">
            Personalised based on your stream, location, and budget preference.
          </p>

          {recommendedColleges.length === 0 ? (
            <Card className="surface-card">
              <CardContent className="pt-6 text-center text-foreground font-bold">
                No colleges found for your selection. Please check your preferences.
              </CardContent>
            </Card>
          ) : (
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-5">
              {recommendedColleges.map((college) => (
                <CollegeCard key={college.id || college.name} college={college} />
              ))}
            </div>
          )}
        </section>

        {/* College Recommendations — appears after "View Colleges" click */}
        {highlightedCourse && (
          <section ref={courseCollegesSectionRef}>
            <div className="flex items-center justify-between gap-2 mb-4">
              <h2 className="text-2xl font-semibold">Colleges for: {highlightedCourse}</h2>
              <Badge variant="secondary">Course Filter</Badge>
            </div>

            {isLoadingColleges ? (
              <Card className="surface-card">
                <CardContent className="pt-6 flex items-center justify-center">
                  <Loader2 className="w-5 h-5 animate-spin text-primary mr-2" />
                  <span className="text-foreground font-bold">Finding best-fit colleges...</span>
                </CardContent>
              </Card>
            ) : courseColleges.length === 0 ? (
              <Card className="surface-card">
                <CardContent className="pt-6 text-foreground font-bold">
                  No colleges found for this specific course. Try a different course or check your preferences.
                </CardContent>
              </Card>
            ) : (
              <div className="grid grid-cols-1 md:grid-cols-2 gap-5">
                {courseColleges.map((college) => (
                  <CollegeCard key={college.id || college.name} college={college} />
                ))}
              </div>
            )}
          </section>
        )}

        {/* Footer actions */}
        <div className="flex flex-col sm:flex-row gap-3">
          <Button onClick={() => router.push("/timeline")}>{t("timeline")}</Button>
          <Button variant="outline" onClick={() => router.push("/quiz")}>Retake Quiz</Button>
          <Button variant="outline" onClick={() => router.push("/dashboard")}>Back to Dashboard</Button>
        </div>
      </div>
    </div>
  )
}
