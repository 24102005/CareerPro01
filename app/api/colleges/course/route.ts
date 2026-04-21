import { type NextRequest, NextResponse } from "next/server"

export async function GET(request: NextRequest) {
  try {
    const { searchParams } = new URL(request.url)
    const course = searchParams.get("course")

    if (!course) {
      return NextResponse.json({ error: "Course parameter is required" }, { status: 400 })
    }

    const mockColleges = [
      {
        id: "iit-delhi",
        name: "Indian Institute of Technology Delhi",
        location: "New Delhi, India",
        courses: ["B.Tech Computer Science", "B.Tech Electrical Engineering", "B.Tech Mechanical Engineering"],
        facilities: ["Central Library", "Innovation Labs", "Hostels", "Sports Complex"],
        rating: 4.8,
        fees: "₹2.5L per year",
        duration: "4 years",
        eligibility: "JEE Advanced qualified",
        website: "https://home.iitd.ac.in/",
      },
      {
        id: "iisc-bangalore",
        name: "Indian Institute of Science",
        location: "Bangalore, India",
        courses: ["B.S. Research", "M.Tech", "Integrated PhD"],
        facilities: ["Advanced Research Labs", "Supercomputing Center", "Library", "Hostels"],
        rating: 4.9,
        fees: "₹3L per year",
        duration: "4 years",
        eligibility: "JEE Advanced/KVPY qualified",
        website: "https://iisc.ac.in/",
      },
      {
        id: "dtu-delhi",
        name: "Delhi Technological University",
        location: "Delhi, India",
        courses: ["B.Tech CSE", "B.Tech Civil", "BBA", "B.Des"],
        facilities: ["Career Cell", "Auditorium", "Labs", "Library"],
        rating: 4.3,
        fees: "₹1.5L per year",
        duration: "4 years",
        eligibility: "JEE Main qualified",
        website: "https://dtu.ac.in/",
      },
      {
        id: "bits-pilani",
        name: "Birla Institute of Technology and Science",
        location: "Pilani, India",
        courses: ["B.E. Computer Science", "B.E. ECE", "M.Sc. Economics"],
        facilities: ["Startup Incubator", "Labs", "Library", "Sports Arena"],
        rating: 4.5,
        fees: "₹4L per year",
        duration: "4 years",
        eligibility: "BITSAT qualified",
        website: "https://www.bits-pilani.ac.in/",
      },
      {
        id: "vit-vellore",
        name: "Vellore Institute of Technology",
        location: "Vellore, India",
        courses: ["B.Tech CSE", "B.Tech AI & DS", "BBA", "M.Tech"],
        facilities: ["Smart Classrooms", "Placement Cell", "Labs", "Hostels"],
        rating: 4.2,
        fees: "₹2L per year",
        duration: "4 years",
        eligibility: "VITEEE qualified",
        website: "https://vit.ac.in/",
      },
      {
        id: "mit-manipal",
        name: "Manipal Institute of Technology",
        location: "Manipal, India",
        courses: ["B.Tech CSE", "B.Tech Biotechnology", "B.Tech ECE"],
        facilities: ["Library", "Makerspace", "Sports Complex", "Hostels"],
        rating: 4.1,
        fees: "₹3.5L per year",
        duration: "4 years",
        eligibility: "MET qualified",
        website: "https://manipal.edu/",
      },
    ]

    const normalizedCourse = course.toLowerCase()
    const filteredColleges = mockColleges.filter((college) =>
      college.courses.some(
        (courseName) =>
          courseName.toLowerCase().includes(normalizedCourse) || normalizedCourse.includes(courseName.toLowerCase()),
      ),
    )

    const fallbackColleges = filteredColleges.length > 0 ? filteredColleges : mockColleges.slice(0, 4)

    return NextResponse.json({
      success: true,
      course,
      colleges: fallbackColleges.slice(0, 6),
    })
  } catch (error) {
    console.error("Error fetching course colleges:", error)
    return NextResponse.json({ error: "Failed to fetch colleges for course" }, { status: 500 })
  }
}
