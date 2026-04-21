"use client"

import { useState, useEffect } from "react"
import { useRouter } from "next/navigation"
import { Button } from "@/components/ui/button"
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card"
import { Input } from "@/components/ui/input"
import { Badge } from "@/components/ui/badge"
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from "@/components/ui/select"
import { Tabs, TabsList, TabsTrigger } from "@/components/ui/tabs"
import { useAuth } from "@/hooks/use-auth"
import { Navigation } from "@/components/navigation"
import {
  MapPin,
  Search,
  Filter,
  Star,
  GraduationCap,
  ExternalLink,
  Loader2,
  AlertCircle,
  IndianRupee,
  BookOpen,
  Shield,
} from "lucide-react"

const BACKEND_URL = process.env.NEXT_PUBLIC_BACKEND_URL || "http://localhost:8000"

interface College {
  id: string
  name: string
  location: string
  state: string
  region: string
  stream: string
  rating: number
  type: string
  courses: string[]
  specialties: string[]
  annual_fees: string
  fee_range: string
  scholarship_available: boolean
}

const STREAM_COLOURS: Record<string, string> = {
  Science: "bg-blue-100 text-blue-800 dark:bg-blue-900 dark:text-blue-200",
  Commerce: "bg-green-100 text-green-800 dark:bg-green-900 dark:text-green-200",
  Arts: "bg-purple-100 text-purple-800 dark:bg-purple-900 dark:text-purple-200",
}

const TYPE_COLOURS: Record<string, string> = {
  "Premier Institute": "bg-yellow-100 text-yellow-800 dark:bg-yellow-900 dark:text-yellow-200",
  Government: "bg-teal-100 text-teal-800 dark:bg-teal-900 dark:text-teal-200",
  Private: "bg-pink-100 text-pink-800 dark:bg-pink-900 dark:text-pink-200",
  Deemed: "bg-orange-100 text-orange-800 dark:bg-orange-900 dark:text-orange-200",
  Autonomous: "bg-indigo-100 text-indigo-800 dark:bg-indigo-900 dark:text-indigo-200",
}

export default function CollegesPage() {
  const { user, loading } = useAuth()
  const router = useRouter()

  const [allColleges, setAllColleges] = useState<College[]>([])
  const [filteredColleges, setFilteredColleges] = useState<College[]>([])
  const [isLoading, setIsLoading] = useState(true)
  const [error, setError] = useState("")

  const [searchTerm, setSearchTerm] = useState("")
  const [selectedStream, setSelectedStream] = useState("all")
  const [selectedState, setSelectedState] = useState("all")
  const [selectedType, setSelectedType] = useState("all")
  const [sortBy, setSortBy] = useState<"rating" | "name" | "fees">("rating")

  // Auth guard
  useEffect(() => {
    if (!loading && !user) {
      router.push("/auth")
    }
  }, [user, loading, router])

  // Fetch all colleges from backend
  useEffect(() => {
    if (!user) return

    const fetchAll = async () => {
      setIsLoading(true)
      setError("")
      try {
        const streams = ["Science", "Commerce", "Arts"]
        const results = await Promise.all(
          streams.map((stream) =>
            fetch(`${BACKEND_URL}/colleges/recommended?stream=${stream}&study_preference=anywhere`)
              .then((r) => r.json())
              .then((data) => (data.colleges as College[]) || [])
          )
        )
        // Merge all streams and deduplicate by id
        const merged = results.flat()
        const seen = new Set<string>()
        const unique = merged.filter((c) => {
          if (seen.has(c.id)) return false
          seen.add(c.id)
          return true
        })
        setAllColleges(unique)
      } catch (err) {
        console.error("Failed to fetch colleges:", err)
        setError("Could not load colleges. Make sure the backend server is running on port 8000.")
      } finally {
        setIsLoading(false)
      }
    }

    fetchAll()
  }, [user])

  // Filter + sort whenever inputs change
  useEffect(() => {
    let filtered = [...allColleges]

    if (searchTerm.trim()) {
      const q = searchTerm.toLowerCase()
      filtered = filtered.filter(
        (c) =>
          c.name.toLowerCase().includes(q) ||
          c.location.toLowerCase().includes(q) ||
          c.state.toLowerCase().includes(q) ||
          c.region.toLowerCase().includes(q) ||
          c.courses.some((course) => course.toLowerCase().includes(q)) ||
          c.specialties.some((s) => s.toLowerCase().includes(q))
      )
    }

    if (selectedStream !== "all") {
      filtered = filtered.filter((c) => c.stream === selectedStream)
    }

    if (selectedState !== "all") {
      filtered = filtered.filter((c) => c.state === selectedState)
    }

    if (selectedType !== "all") {
      filtered = filtered.filter((c) => c.type === selectedType)
    }

    filtered.sort((a, b) => {
      if (sortBy === "rating") return b.rating - a.rating
      if (sortBy === "name") return a.name.localeCompare(b.name)
      if (sortBy === "fees") {
        const order = ["low", "medium", "high", "premium"]
        return order.indexOf(a.fee_range || "medium") - order.indexOf(b.fee_range || "medium")
      }
      return 0
    })

    setFilteredColleges(filtered)
  }, [allColleges, searchTerm, selectedStream, selectedState, selectedType, sortBy])

  const clearFilters = () => {
    setSearchTerm("")
    setSelectedStream("all")
    setSelectedState("all")
    setSelectedType("all")
    setSortBy("rating")
  }

  const availableStates = Array.from(new Set(allColleges.map((c) => c.state))).sort()
  const availableTypes = Array.from(new Set(allColleges.map((c) => c.type))).sort()

  // Loading
  if (loading || isLoading) {
    return (
      <div className="min-h-screen bg-background">
        <Navigation />
        <div className="max-w-7xl mx-auto px-4 py-12 flex items-center justify-center min-h-[60vh]">
          <div className="text-center">
            <Loader2 className="h-16 w-16 animate-spin text-primary mx-auto mb-4" />
            <p className="text-foreground font-medium text-lg">Loading colleges from across India…</p>
          </div>
        </div>
      </div>
    )
  }

  if (!user) return null

  // Error
  if (error) {
    return (
      <div className="min-h-screen bg-background">
        <Navigation />
        <div className="max-w-7xl mx-auto px-4 py-12">
          <Card className="surface-card text-center">
            <CardContent className="py-12 px-6">
              <AlertCircle className="h-16 w-16 text-destructive mx-auto mb-4" />
              <p className="text-destructive font-semibold mb-6 text-lg">{error}</p>
              <Button onClick={() => window.location.reload()}>Try Again</Button>
            </CardContent>
          </Card>
        </div>
      </div>
    )
  }

  return (
    <div className="min-h-screen bg-background">
      <Navigation />
      <div className="page-shell">

        {/* ── Header ── */}
        <div className="mb-8">
          <div className="flex items-center space-x-3 mb-3">
            <GraduationCap className="w-8 h-8 text-primary" />
            <h1 className="text-3xl font-bold text-foreground">Colleges Across India</h1>
          </div>
          <div className="flex items-center space-x-3 text-sm text-muted-foreground">
            <div className="flex items-center space-x-1">
              <MapPin className="w-4 h-4" />
              <span>Showing colleges from all regions of India</span>
            </div>
            <Badge variant="outline">{allColleges.length} colleges total</Badge>
          </div>
        </div>

        {/* ── Search & Filters ── */}
        <Card className="mb-6 surface-card">
          <CardHeader className="pb-3">
            <CardTitle className="flex items-center space-x-2 text-base">
              <Filter className="w-4 h-4" />
              <span>Search &amp; Filter</span>
            </CardTitle>
          </CardHeader>
          <CardContent>
            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-5 gap-3">
              {/* Search */}
              <div className="relative sm:col-span-2 lg:col-span-1">
                <Search className="absolute left-3 top-3 h-4 w-4 text-muted-foreground" />
                <Input
                  id="college-search"
                  placeholder="Search name, course, city…"
                  value={searchTerm}
                  onChange={(e) => setSearchTerm(e.target.value)}
                  className="pl-10"
                />
              </div>

              {/* Stream */}
              <Select value={selectedStream} onValueChange={setSelectedStream}>
                <SelectTrigger id="stream-filter">
                  <SelectValue placeholder="Stream" />
                </SelectTrigger>
                <SelectContent>
                  <SelectItem value="all">All Streams</SelectItem>
                  <SelectItem value="Science">Science</SelectItem>
                  <SelectItem value="Commerce">Commerce</SelectItem>
                  <SelectItem value="Arts">Arts</SelectItem>
                </SelectContent>
              </Select>

              {/* State */}
              <Select value={selectedState} onValueChange={setSelectedState}>
                <SelectTrigger id="state-filter">
                  <SelectValue placeholder="State" />
                </SelectTrigger>
                <SelectContent>
                  <SelectItem value="all">All States</SelectItem>
                  {availableStates.map((state) => (
                    <SelectItem key={state} value={state}>
                      {state}
                    </SelectItem>
                  ))}
                </SelectContent>
              </Select>

              {/* Type */}
              <Select value={selectedType} onValueChange={setSelectedType}>
                <SelectTrigger id="type-filter">
                  <SelectValue placeholder="Type" />
                </SelectTrigger>
                <SelectContent>
                  <SelectItem value="all">All Types</SelectItem>
                  {availableTypes.map((t) => (
                    <SelectItem key={t} value={t}>
                      {t}
                    </SelectItem>
                  ))}
                </SelectContent>
              </Select>

              {/* Sort */}
              <Select value={sortBy} onValueChange={(v) => setSortBy(v as typeof sortBy)}>
                <SelectTrigger id="sort-filter">
                  <SelectValue placeholder="Sort By" />
                </SelectTrigger>
                <SelectContent>
                  <SelectItem value="rating">Highest Rated</SelectItem>
                  <SelectItem value="name">A → Z</SelectItem>
                  <SelectItem value="fees">Lowest Fees First</SelectItem>
                </SelectContent>
              </Select>
            </div>

            {/* Tabs for type */}
            <div className="mt-4">
              <Tabs value={selectedType} onValueChange={setSelectedType} className="w-full">
                <TabsList className="flex flex-wrap h-auto gap-1 bg-muted p-1">
                  <TabsTrigger value="all" className="text-xs px-3 py-1">All Types</TabsTrigger>
                  <TabsTrigger value="Premier Institute" className="text-xs px-3 py-1">Premier</TabsTrigger>
                  <TabsTrigger value="Government" className="text-xs px-3 py-1">Government</TabsTrigger>
                  <TabsTrigger value="Private" className="text-xs px-3 py-1">Private</TabsTrigger>
                  <TabsTrigger value="Deemed" className="text-xs px-3 py-1">Deemed</TabsTrigger>
                  <TabsTrigger value="Autonomous" className="text-xs px-3 py-1">Autonomous</TabsTrigger>
                </TabsList>
              </Tabs>
            </div>

            {(searchTerm || selectedStream !== "all" || selectedState !== "all" || selectedType !== "all") && (
              <div className="mt-3 flex justify-end">
                <Button variant="ghost" size="sm" onClick={clearFilters}>
                  Clear all filters
                </Button>
              </div>
            )}
          </CardContent>
        </Card>

        {/* ── Results Summary ── */}
        <p className="text-sm text-muted-foreground mb-4 font-medium">
          Showing <span className="text-foreground font-bold">{filteredColleges.length}</span> of{" "}
          <span className="text-foreground font-bold">{allColleges.length}</span> colleges
        </p>

        {/* ── College Cards ── */}
        {filteredColleges.length === 0 ? (
          <Card className="text-center py-16 surface-card">
            <CardContent>
              <GraduationCap className="w-14 h-14 text-muted-foreground mx-auto mb-4" />
              <h3 className="text-lg font-semibold text-foreground mb-2">No colleges found</h3>
              <p className="text-muted-foreground mb-5">Try adjusting your search or filters.</p>
              <Button onClick={clearFilters}>Clear All Filters</Button>
            </CardContent>
          </Card>
        ) : (
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-5">
            {filteredColleges.map((college) => (
              <Card
                key={college.id}
                className="surface-card hover:shadow-md transition-shadow border border-border"
              >
                <CardHeader className="pb-2">
                  <div className="flex justify-between items-start gap-2">
                    <div className="flex-1 min-w-0">
                      <h3 className="font-bold text-foreground text-base leading-snug mb-1 truncate">
                        {college.name}
                      </h3>
                      <div className="flex items-center gap-1 text-muted-foreground text-xs mb-2">
                        <MapPin className="w-3 h-3 shrink-0" />
                        <span className="truncate">{college.location}, {college.state}</span>
                      </div>
                      <div className="flex items-center gap-2">
                        <div className="flex items-center gap-0.5">
                          <Star className="w-3.5 h-3.5 text-yellow-500 fill-yellow-500" />
                          <span className="text-xs font-semibold">{college.rating.toFixed(1)}</span>
                        </div>
                        <span className="text-muted-foreground text-xs">{college.region}</span>
                      </div>
                    </div>
                    <div className="flex flex-col items-end gap-1 shrink-0">
                      <span
                        className={`text-xs font-semibold px-2 py-0.5 rounded-full ${
                          TYPE_COLOURS[college.type] || "bg-muted text-muted-foreground"
                        }`}
                      >
                        {college.type}
                      </span>
                      <span
                        className={`text-xs font-medium px-2 py-0.5 rounded-full ${
                          STREAM_COLOURS[college.stream] || "bg-muted text-muted-foreground"
                        }`}
                      >
                        {college.stream}
                      </span>
                    </div>
                  </div>
                </CardHeader>

                <CardContent className="pt-0 space-y-3">
                  {/* Courses */}
                  <div>
                    <h4 className="flex items-center gap-1 text-xs font-semibold text-foreground mb-1.5">
                      <BookOpen className="w-3 h-3" /> Courses Offered
                    </h4>
                    <div className="flex flex-wrap gap-1">
                      {college.courses.slice(0, 4).map((course, i) => (
                        <Badge key={i} variant="secondary" className="text-xs px-2 py-0.5">
                          {course}
                        </Badge>
                      ))}
                      {college.courses.length > 4 && (
                        <Badge variant="outline" className="text-xs px-2 py-0.5">
                          +{college.courses.length - 4} more
                        </Badge>
                      )}
                    </div>
                  </div>

                  {/* Specialties */}
                  {college.specialties?.length > 0 && (
                    <div>
                      <h4 className="text-xs font-semibold text-foreground mb-1.5">Specialties</h4>
                      <div className="flex flex-wrap gap-1">
                        {college.specialties.slice(0, 3).map((s, i) => (
                          <Badge key={i} variant="outline" className="text-xs px-2 py-0.5">
                            {s}
                          </Badge>
                        ))}
                        {college.specialties.length > 3 && (
                          <Badge variant="outline" className="text-xs px-2 py-0.5">
                            +{college.specialties.length - 3}
                          </Badge>
                        )}
                      </div>
                    </div>
                  )}

                  {/* Footer row: fees + scholarship */}
                  <div className="flex items-center justify-between pt-2 border-t border-border">
                    <div className="flex items-center gap-1 text-sm">
                      <IndianRupee className="w-3.5 h-3.5 text-primary" />
                      <span className="text-xs font-medium text-foreground">{college.annual_fees || "Contact college"}</span>
                    </div>
                    <div className="flex items-center gap-2">
                      {college.scholarship_available && (
                        <div className="flex items-center gap-1 text-xs text-green-600 dark:text-green-400">
                          <Shield className="w-3 h-3" />
                          <span>Scholarship</span>
                        </div>
                      )}
                      <Badge
                        variant="outline"
                        className="text-xs capitalize"
                      >
                        {college.fee_range} fees
                      </Badge>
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
