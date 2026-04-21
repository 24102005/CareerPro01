"use client"

import { useState, useEffect } from "react"
import { useRouter } from "next/navigation"
import { Button } from "@/components/ui/button"
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { Badge } from "@/components/ui/badge"
import { Progress } from "@/components/ui/progress"
import { useAuth } from "@/hooks/use-auth"
import { useLanguage } from "@/hooks/use-language"
import { Navigation } from "@/components/navigation"
import { getBackendUrl } from "@/lib/api-config"
import {
  Brain,
  BookOpen,
  MapPin,
  Calendar,
  MessageCircle,
  TrendingUp,
  Clock,
  CheckCircle,
  AlertCircle,
  Star,
  ChevronRight,
  Loader2,
  GraduationCap,
  ArrowRight,
  Sparkles,
  Target,
  Flame,
} from "lucide-react"

interface DashboardData {
  user: {
    name: string
    completedQuiz: boolean
    quizScore: number
    recommendedStream: string
  }
  quickStats: {
    totalRecommendations: number
    nearbyColleges: number
    upcomingDeadlines: number
    scholarshipsAvailable: number
  }
  recentRecommendations: Array<{
    title: string
    matchPercentage: number
    type: string
  }>
  upcomingEvents: Array<{
    title: string
    date: string
    type: string
    daysLeft: number
  }>
  progressData: {
    profileCompletion: number
    careerExploration: number
  }
}

export default function DashboardPage() {
  const BACKEND_URL = getBackendUrl()
  const { user, loading } = useAuth()
  const { t } = useLanguage()
  const router = useRouter()
  const [dashboardData, setDashboardData] = useState<DashboardData | null>(null)
  const [isLoading, setIsLoading] = useState(true)
  const [error, setError] = useState("")

  useEffect(() => {
    if (!loading && !user) {
      router.push("/auth")
    }
  }, [user, loading, router])

  useEffect(() => {
    if (user) {
      fetchDashboardData()
    }
  }, [user])

  const fetchDashboardData = async () => {
    setIsLoading(true)
    setError("")

    try {
      const quizCompleted = localStorage.getItem("quizCompleted") === "true"
      const quizAnswers = localStorage.getItem("quizAnswers")
      const quizModelInput = localStorage.getItem("quizModelInput")

      let backendRecommendation:
        | {
            predicted_stream: string
            courses: string[]
            career_paths: string[]
          }
        | undefined

      if (quizCompleted && quizAnswers) {
        const parsedAnswers = JSON.parse(quizAnswers)
        const parsedModelInput = quizModelInput ? JSON.parse(quizModelInput) : null

        const response = await fetch(`${BACKEND_URL}/recommend`, {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify({
            user_id: user?.uid,
            answers: parsedAnswers,
            data: parsedModelInput,
          }),
        })

        if (!response.ok) {
          throw new Error("Failed to fetch recommendation from backend")
        }

        backendRecommendation = await response.json()
      }

      const mockData: DashboardData = {
        user: {
          name: user?.email?.split("@")[0] || "Student",
          completedQuiz: quizCompleted,
          quizScore: quizCompleted ? 87 : 0,
          recommendedStream: backendRecommendation?.predicted_stream || (quizCompleted ? "Science" : ""),
        },
        quickStats: {
          totalRecommendations: backendRecommendation?.career_paths?.length || (quizCompleted ? 3 : 0),
          nearbyColleges: 12,
          upcomingDeadlines: 4,
          scholarshipsAvailable: 8,
        },
        recentRecommendations: quizCompleted
          ? (backendRecommendation?.career_paths || ["Career Option 1", "Career Option 2", "Career Option 3"])
              .slice(0, 3)
              .map((title, index) => ({
                title,
                matchPercentage: 92 - index * 4,
                type: "Career",
              }))
          : [],
        upcomingEvents: [
          { title: "JEE Main Registration", date: "2024-12-01", type: "exam", daysLeft: 5 },
          { title: "NEET Application Deadline", date: "2024-12-15", type: "deadline", daysLeft: 19 },
          { title: "Merit Scholarship", date: "2024-12-20", type: "scholarship", daysLeft: 24 },
        ],
        progressData: {
          profileCompletion: quizCompleted ? 75 : 25,
          careerExploration: quizCompleted ? 60 : 10,
        },
      }

      setDashboardData(mockData)
    } catch (err) {
      console.error("Error fetching dashboard data:", err)
      setError("Failed to load dashboard. Please try again.")
    } finally {
      setIsLoading(false)
    }
  }

  if (loading || isLoading) {
    return (
      <div className="min-h-screen bg-background dark:bg-gradient-to-br dark:from-blue-950 dark:to-purple-950">
        <Navigation />
        <div className="max-w-7xl mx-auto px-4 py-12">
          <div className="flex items-center justify-center min-h-[400px]">
            <div className="text-center">
              <Loader2 className="h-16 w-16 animate-spin text-primary mx-auto mb-4" />
              <p className="text-foreground font-bold text-lg">{t("loading")}</p>
            </div>
          </div>
        </div>
      </div>
    )
  }

  if (!user) return null

  if (error) {
    return (
      <div className="min-h-screen bg-background">
        <Navigation />
        <div className="max-w-7xl mx-auto px-4 py-12">
          <Card className="rounded-2xl shadow-lg border-border text-center bg-card">
            <CardContent className="py-12 px-6">
              <AlertCircle className="h-16 w-16 text-destructive mx-auto mb-4" />
              <p className="text-destructive font-bold mb-6 text-lg">{error}</p>
              <Button 
                onClick={fetchDashboardData} 
                className="h-12 px-6 bg-gradient-to-r from-blue-500 to-purple-600 text-white rounded-xl font-bold hover:shadow-lg hover:shadow-purple-500/30"
              >
                Try Again
              </Button>
            </CardContent>
          </Card>
        </div>
      </div>
    )
  }

  if (!dashboardData) return null

  const quickActions = [
    { title: t("quizTitle"), description: "Take your career assessment", icon: BookOpen, href: "/quiz", color: "from-blue-500 to-cyan-500", completed: dashboardData.user.completedQuiz },
    { title: t("recommendations"), description: "Personalized career paths", icon: Brain, href: "/recommendations", color: "from-purple-500 to-pink-500", disabled: !dashboardData.user.completedQuiz },
    { title: t("colleges"), description: "Explore colleges nationwide", icon: MapPin, href: "/colleges", color: "from-cyan-500 to-blue-500" },
    { title: t("timeline"), description: "Track important dates", icon: Calendar, href: "/timeline", color: "from-orange-500 to-red-500" },
    { title: t("chatbot"), description: "Get instant guidance", icon: MessageCircle, href: "/chatbot", color: "from-green-500 to-teal-500" },
  ]

  return (
    <div className="min-h-screen bg-background dark:bg-gradient-to-br dark:from-blue-950 dark:to-purple-950">
      <Navigation />
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 space-y-8">
        {/* Hero Section */}
        <div className="relative overflow-hidden rounded-2xl bg-gradient-to-r from-blue-500 via-purple-500 to-pink-500 p-8 md:p-12 text-white shadow-lg">
          <div className="absolute inset-0 bg-black/20" />
          <div className="relative z-10">
            <div className="flex items-start justify-between mb-4">
              <div>
                <p className="text-white text-sm font-bold mb-2 flex items-center gap-2">
                  <Sparkles className="w-4 h-4" /> Welcome back
                </p>
                <h1 className="text-4xl md:text-5xl font-bold mb-2">Hi, {dashboardData.user.name}! 👋</h1>
                <p className="text-white text-lg font-semibold">
                  {dashboardData.user.completedQuiz
                    ? `Your recommended stream: ${dashboardData.user.recommendedStream}`
                    : "Ready to discover your perfect career path?"}
                </p>
              </div>
              <div className="hidden md:block text-6xl opacity-30">🎯</div>
            </div>
            {dashboardData.user.completedQuiz && (
              <div className="flex gap-2 mt-6">
                <Badge className="bg-white/20 text-white border-white/30 backdrop-blur font-bold">Quiz Score: {dashboardData.user.quizScore}%</Badge>
                <Badge className="bg-white/20 text-white border-white/30 backdrop-blur font-bold">{dashboardData.recentRecommendations.length} Career Matches</Badge>
              </div>
            )}
          </div>
        </div>

        {/* Quick Stats */}
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
          {[
            { icon: Brain, label: "Career Matches", value: dashboardData.quickStats.totalRecommendations, color: "from-blue-500 to-blue-600" },
            { icon: MapPin, label: "Nearby Colleges", value: dashboardData.quickStats.nearbyColleges, color: "from-purple-500 to-purple-600" },
            { icon: Clock, label: "Upcoming", value: dashboardData.quickStats.upcomingDeadlines, color: "from-cyan-500 to-cyan-600" },
            { icon: Star, label: "Scholarships", value: dashboardData.quickStats.scholarshipsAvailable, color: "from-orange-500 to-orange-600" },
          ].map((stat, idx) => {
            const Icon = stat.icon
            return (
              <Card key={idx} className="card-glow border-0 shadow-md">
                <CardContent className="p-6">
                  <div className="flex items-center justify-between">
                    <div>
                      <p className="text-sm font-bold text-foreground mb-1">{stat.label}</p>
                      <p className="text-3xl font-bold text-foreground">{stat.value}</p>
                    </div>
                    <div className={`p-3 rounded-lg bg-gradient-to-br ${stat.color}`}>
                      <Icon className="w-6 h-6 text-white" />
                    </div>
                  </div>
                </CardContent>
              </Card>
            )
          })}
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
          {/* Main Content */}
          <div className="lg:col-span-2 space-y-8">
            {/* Quick Actions */}
            <div>
              <h2 className="text-2xl font-bold text-foreground mb-4 flex items-center gap-2">
                <Target className="w-6 h-6 text-primary" />
                Get Started
              </h2>
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                {quickActions.map((action, index) => {
                  const Icon = action.icon
                  return (
                    <button key={index} onClick={() => router.push(action.href)} disabled={action.disabled} className="group relative overflow-hidden rounded-xl transition-all duration-300 hover:-translate-y-1 hover:shadow-lg disabled:opacity-50 disabled:cursor-not-allowed">
                      <div className={`absolute inset-0 bg-gradient-to-br ${action.color} opacity-90 group-hover:opacity-100 transition-opacity`} />
                      <div className="relative p-6 text-white text-left">
                        <div className="flex items-start justify-between mb-3">
                          <Icon className="w-8 h-8" />
                          {action.completed && <CheckCircle className="w-5 h-5 text-green-300" />}
                        </div>
                        <h3 className="font-bold text-lg mb-1">{action.title}</h3>
                        <p className="text-sm text-white/90 font-bold">{action.description}</p>
                        <div className="mt-4 flex items-center gap-2 text-sm font-bold text-white group-hover:translate-x-1 transition-transform">
                          Get Started <ArrowRight className="w-4 h-4" />
                        </div>
                      </div>
                    </button>
                  )
                })}
              </div>
            </div>

            {/* Progress */}
            <Card className="border-0 shadow-md">
              <CardHeader>
                <CardTitle className="text-lg font-bold flex items-center gap-2 text-foreground">
                  <TrendingUp className="w-5 h-5 text-primary" />
                  Your Progress
                </CardTitle>
              </CardHeader>
              <CardContent className="space-y-6">
                <div>
                  <div className="flex justify-between items-center mb-3">
                    <span className="text-sm font-bold text-foreground">Profile Completion</span>
                    <span className="text-sm font-bold text-foreground">{dashboardData.progressData.profileCompletion}%</span>
                  </div>
                  <Progress value={dashboardData.progressData.profileCompletion} className="h-3" />
                </div>
                <div>
                  <div className="flex justify-between items-center mb-3">
                    <span className="text-sm font-bold text-foreground">Career Exploration</span>
                    <span className="text-sm font-bold text-foreground">{dashboardData.progressData.careerExploration}%</span>
                  </div>
                  <Progress value={dashboardData.progressData.careerExploration} className="h-3" />
                </div>
              </CardContent>
            </Card>

            {/* Top Career Matches */}
            {dashboardData.recentRecommendations.length > 0 && (
              <Card className="border-0 shadow-md">
                <CardHeader>
                  <div className="flex justify-between items-center">
                    <CardTitle className="text-lg font-bold flex items-center gap-2 text-foreground">
                      <Flame className="w-5 h-5 text-orange-500" />
                      Top Career Matches
                    </CardTitle>
                    <Button variant="ghost" size="sm" onClick={() => router.push("/recommendations")} className="text-primary hover:bg-primary/10 font-bold">
                      View All <ChevronRight className="w-4 h-4" />
                    </Button>
                  </div>
                  <CardDescription className="text-foreground font-bold">Based on your quiz results</CardDescription>
                </CardHeader>
                <CardContent className="space-y-3">
                  {dashboardData.recentRecommendations.map((rec, index) => (
                    <div key={index} className="flex items-center justify-between p-4 rounded-lg bg-gradient-to-r from-primary/5 to-secondary/5 border border-primary/10 hover:border-primary/30 transition-colors">
                      <div className="flex items-center gap-3">
                        <div className="w-10 h-10 rounded-lg bg-gradient-to-br from-primary to-secondary flex items-center justify-center">
                          <Brain className="w-5 h-5 text-white" />
                        </div>
                        <div>
                          <p className="font-bold text-foreground">{rec.title}</p>
                          <p className="text-xs font-bold text-foreground">{rec.type}</p>
                        </div>
                      </div>
                      <Badge className={rec.matchPercentage >= 90 ? 'bg-green-100 text-green-800 dark:bg-green-900/30 dark:text-green-400 font-bold' : 'bg-blue-100 text-blue-800 dark:bg-blue-900/30 dark:text-blue-400 font-bold'}>
                        {rec.matchPercentage}%
                      </Badge>
                    </div>
                  ))}
                </CardContent>
              </Card>
            )}
          </div>

          {/* Sidebar */}
          <div className="space-y-6">
            {/* Quiz Status */}
            <Card className="border-0 shadow-md bg-gradient-to-br from-primary/10 to-secondary/10 border border-primary/20">
              <CardHeader>
                <CardTitle className="text-lg font-bold text-foreground">Career Assessment</CardTitle>
              </CardHeader>
              <CardContent>
                {dashboardData.user.completedQuiz ? (
                  <div className="text-center space-y-4">
                    <div className="inline-block p-3 rounded-full bg-green-100 dark:bg-green-900/30">
                      <CheckCircle className="w-8 h-8 text-green-600 dark:text-green-400" />
                    </div>
                    <div>
                      <p className="font-bold text-foreground">Assessment Complete!</p>
                      <p className="text-sm text-foreground font-bold mt-1">
                        Score: {dashboardData.user.quizScore}%
                      </p>
                    </div>
                    <Badge className="bg-primary/20 text-primary border border-primary/30 font-bold">
                      {dashboardData.user.recommendedStream}
                    </Badge>
                    <Button
                      size="sm"
                      variant="ghost"
                      onClick={() => router.push("/quiz")}
                      className="w-full text-primary hover:bg-primary/10 font-bold"
                    >
                      Retake Quiz
                    </Button>
                  </div>
                ) : (
                  <div className="text-center space-y-4">
                    <div className="inline-block p-3 rounded-full bg-primary/20">
                      <BookOpen className="w-8 h-8 text-primary" />
                    </div>
                    <div>
                      <p className="font-bold text-foreground">Ready to Begin?</p>
                      <p className="text-sm font-bold text-foreground mt-1">
                        Take a 10-minute career quiz
                      </p>
                    </div>
                    <Button
                      onClick={() => router.push("/quiz")}
                      className="w-full bg-gradient-to-r from-blue-500 to-purple-600 text-white hover:shadow-lg hover:shadow-purple-500/30 font-bold"
                    >
                      Start Quiz
                    </Button>
                  </div>
                )}
              </CardContent>
            </Card>

            {/* Upcoming Events */}
            <Card className="border-0 shadow-md">
              <CardHeader>
                <CardTitle className="text-lg font-bold flex items-center gap-2 text-foreground">
                  <Calendar className="w-5 h-5 text-secondary" />
                  Upcoming
                </CardTitle>
              </CardHeader>
              <CardContent className="space-y-3">
                {dashboardData.upcomingEvents.map((event, index) => (
                  <div key={index} className="flex items-start justify-between p-3 rounded-lg bg-muted/50 hover:bg-muted transition-colors">
                    <div>
                      <p className="font-bold text-foreground text-sm">{event.title}</p>
                      <p className="text-xs font-bold text-foreground capitalize mt-1">{event.type}</p>
                    </div>
                    <Badge 
                      variant="outline"
                      className={event.daysLeft <= 7 ? "bg-destructive/20 text-destructive border-destructive/30 text-xs whitespace-nowrap font-bold" : "bg-primary/20 text-primary border-primary/30 text-xs whitespace-nowrap font-bold"}
                    >
                      {event.daysLeft}d
                    </Badge>
                  </div>
                ))}
                <Button
                  variant="ghost"
                  size="sm"
                  className="w-full text-secondary hover:bg-secondary/10 mt-4 font-bold"
                  onClick={() => router.push("/timeline")}
                >
                  View Timeline <ChevronRight className="w-4 h-4" />
                </Button>
              </CardContent>
            </Card>

            {/* Help */}
            <Card className="border-0 shadow-md">
              <CardHeader>
                <CardTitle className="text-lg font-bold text-foreground">Need Help?</CardTitle>
              </CardHeader>
              <CardContent className="space-y-2">
                <Button variant="outline" size="sm" className="w-full justify-start bg-transparent hover:bg-accent/10 font-bold text-foreground" onClick={() => router.push("/chatbot")}>
                  <MessageCircle className="w-4 h-4 mr-2" />
                  Chat with Career Buddy
                </Button>
                <Button variant="outline" size="sm" className="w-full justify-start bg-transparent hover:bg-accent/10 font-bold text-foreground">
                  <BookOpen className="w-4 h-4 mr-2" />
                  Browse Resources
                </Button>
              </CardContent>
            </Card>
          </div>
        </div>
      </div>
    </div>
  )
}
