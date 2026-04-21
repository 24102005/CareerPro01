"use client"

import { useEffect, useMemo, useState } from "react"
import { useRouter, useSearchParams } from "next/navigation"
import { Navigation } from "@/components/navigation"
import { useAuth } from "@/hooks/use-auth"
import { Button } from "@/components/ui/button"
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { Badge } from "@/components/ui/badge"
import { Input } from "@/components/ui/input"
import { MapPin, Building2, Loader2, Search, GraduationCap, RefreshCw } from "lucide-react"

interface College {
  id: string
  name: string
  location: string
  city?: string
  state?: string
  courses: string[]
  facilities: string[]
  description?: string
}

export default function CollegeRecommendationsPage() {
  const { user, loading } = useAuth()
  const router = useRouter()
  const searchParams = useSearchParams()
  const courseParam = searchParams.get("course") || ""

  const [query, setQuery] = useState(courseParam)
  const [colleges, setColleges] = useState<College[]>([])
  const [isLoading, setIsLoading] = useState(true)
  const [error, setError] = useState("")

  useEffect(() => {
    if (!loading && !user) {
      router.push("/auth")
    }
  }, [loading, user, router])

  useEffect(() => {
    if (user) {
      loadColleges(courseParam)
    }
  }, [user, courseParam])

  const loadColleges = async (course = "") => {
    setIsLoading(true)
    setError("")

    try {
      const url = `/api/colleges${course ? `?course=${encodeURIComponent(course)}` : ""}`
      const response = await fetch(url)
      if (!response.ok) {
        throw new Error("Failed to load colleges")
      }

      const data = await response.json()
      const normalizedColleges = (data.colleges || []).map((college: any) => ({
        id: college.id,
        name: college.name,
        location: college.location,
        city: college.city,
        state: college.state,
        courses: college.courses || [],
        facilities: college.facilities || ["Library", "Labs", "Placement Cell"],
        description: college.description,
      }))

      setColleges(normalizedColleges)
    } catch (fetchError) {
      console.error(fetchError)
      setError("Unable to load college recommendations. Please try again.")
      setColleges([])
    } finally {
      setIsLoading(false)
    }
  }

  const visibleColleges = useMemo(() => {
    if (!query.trim()) return colleges
    const normalized = query.toLowerCase()
    return colleges.filter(
      (college) =>
        college.name.toLowerCase().includes(normalized) ||
        college.location.toLowerCase().includes(normalized) ||
        college.courses.some((course) => course.toLowerCase().includes(normalized)),
    )
  }, [colleges, query])

  if (loading || isLoading) {
    return (
      <div className="min-h-screen bg-background">
        <Navigation />
        <div className="max-w-6xl mx-auto p-6">
          <div className="min-h-[380px] flex items-center justify-center text-foreground font-bold">
            <Loader2 className="w-6 h-6 animate-spin mr-2" />
            Loading college recommendations...
          </div>
        </div>
      </div>
    )
  }

  if (!user) return null

  return (
    <div className="min-h-screen bg-background">
      <Navigation />
      <div className="max-w-6xl mx-auto p-6 space-y-6">
        <div>
          <div className="flex items-center gap-2 mb-2">
            <GraduationCap className="w-8 h-8 text-primary" />
            <h1 className="text-3xl font-bold text-foreground">College Recommendation Page</h1>
          </div>
          <p className="text-foreground font-bold">Discover recommended colleges with key details and facilities.</p>
        </div>

        <Card>
          <CardContent className="pt-6">
            <div className="flex flex-col sm:flex-row gap-3">
              <div className="relative flex-1">
                <Search className="w-4 h-4 text-foreground absolute left-3 top-3" />
                <Input
                  value={query}
                  onChange={(event) => setQuery(event.target.value)}
                  className="pl-10"
                  placeholder="Search by college, location, or course"
                />
              </div>
              <Button variant="outline" onClick={() => loadColleges(query)} className="gap-2">
                <RefreshCw className="w-4 h-4" />
                Refresh
              </Button>
            </div>
          </CardContent>
        </Card>

        {error ? (
          <Card>
            <CardContent className="pt-6 text-destructive">{error}</CardContent>
          </Card>
        ) : visibleColleges.length === 0 ? (
          <Card>
            <CardContent className="pt-6 text-foreground font-bold">No colleges matched your search.</CardContent>
          </Card>
        ) : (
          <div className="grid grid-cols-1 md:grid-cols-2 gap-5">
            {visibleColleges.map((college) => (
              <Card key={college.id} className="hover:shadow-lg transition-shadow">
                <CardHeader>
                  <CardTitle className="flex items-center gap-2 text-lg">
                    <Building2 className="w-5 h-5 text-primary" />
                    {college.name}
                  </CardTitle>
                  <CardDescription className="flex items-center gap-1">
                    <MapPin className="w-4 h-4" />
                    {college.location}
                  </CardDescription>
                </CardHeader>
                <CardContent className="space-y-4">
                  <div>
                    <p className="text-sm font-medium text-foreground mb-2">Courses</p>
                    <div className="flex flex-wrap gap-1">
                      {college.courses.map((course) => (
                        <Badge key={course} variant="secondary" className="text-xs">
                          {course}
                        </Badge>
                      ))}
                    </div>
                  </div>

                  <div>
                    <p className="text-sm font-medium text-foreground mb-2">Facilities</p>
                    <div className="flex flex-wrap gap-1">
                      {college.facilities.map((facility) => (
                        <Badge key={facility} variant="outline" className="text-xs">
                          {facility}
                        </Badge>
                      ))}
                    </div>
                  </div>
                </CardContent>
              </Card>
            ))}
          </div>
        )}
      </div>
    </div>
  )
}
