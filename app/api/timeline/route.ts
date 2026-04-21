import { type NextRequest, NextResponse } from "next/server"

export async function GET(request: NextRequest) {
  try {
    // Simulate processing delay
    await new Promise((resolve) => setTimeout(resolve, 1000))

    // Mock timeline events - in a real app, this would query your Django backend
    const mockEvents = [
      {
        id: "1",
        title: "JEE Main 2026 Registration Window",
        description: "Joint Entrance Examination registration for engineering admissions.",
        date: "2026-10-20",
        endDate: "2026-11-20",
        type: "exam" as const,
        priority: "high" as const,
        status: "upcoming" as const,
        institution: "National Testing Agency",
        eligibility: ["12th Pass", "Physics, Chemistry, Math"],
        link: "https://jeemain.nta.nic.in",
      },
      {
        id: "2",
        title: "NEET 2026 Application Deadline",
        description: "Final date to apply for National Eligibility cum Entrance Test.",
        date: "2026-11-30",
        type: "deadline" as const,
        priority: "high" as const,
        status: "upcoming" as const,
        institution: "National Testing Agency",
        eligibility: ["12th Pass", "Biology, Physics, Chemistry"],
        link: "https://neet.nta.nic.in",
      },
      {
        id: "3",
        title: "J&K Merit Scholarship (UG) Application",
        description: "Scholarship support for meritorious students pursuing undergraduate programs.",
        date: "2026-11-25",
        type: "scholarship" as const,
        priority: "medium" as const,
        status: "upcoming" as const,
        amount: "₹60,000 per year",
        eligibility: ["Engineering Student", "Minimum 85% marks", "Family income < ₹8 LPA"],
        link: "https://scholarships.gov.in",
      },
      {
        id: "4",
        title: "J&K Engineering Counseling Round 1",
        description: "State counseling for engineering admissions through J&K BOPEE.",
        date: "2026-12-10",
        endDate: "2026-12-20",
        type: "admission" as const,
        priority: "high" as const,
        status: "upcoming" as const,
        institution: "J&K BOPEE",
        eligibility: ["Valid entrance score", "Document verification completed"],
        link: "https://www.jkbopee.gov.in",
      },
      {
        id: "5",
        title: "National Means-cum-Merit Scholarship",
        description: "Scholarship application support for eligible students.",
        date: "2027-01-05",
        type: "scholarship" as const,
        priority: "medium" as const,
        status: "upcoming" as const,
        amount: "₹12,000 per year",
        eligibility: ["Income criteria met", "Academic performance criteria"],
        link: "https://scholarships.gov.in",
      },
      {
        id: "6",
        title: "CUET UG 2027 Registration",
        description: "Common University Entrance Test registration begins for UG admissions.",
        date: "2027-02-15",
        type: "exam" as const,
        priority: "medium" as const,
        status: "upcoming" as const,
        institution: "National Testing Agency",
        eligibility: ["Class 12 pass/appearing"],
        link: "https://cuet.samarth.ac.in",
      },
      {
        id: "7",
        title: "Medical Admissions Counseling",
        description: "State medical counseling session for MBBS and allied courses.",
        date: "2027-03-01",
        endDate: "2027-03-10",
        type: "admission" as const,
        priority: "medium" as const,
        status: "upcoming" as const,
        institution: "J&K BOPEE",
        eligibility: ["NEET qualified", "State domicile"],
        link: "https://www.jkbopee.gov.in",
      },
      {
        id: "8",
        title: "CAT 2025 Results",
        description: "Common Admission Test results released for MBA admissions.",
        date: "2025-12-21",
        type: "exam" as const,
        priority: "medium" as const,
        status: "past" as const,
        institution: "Indian Institutes of Management",
        eligibility: ["Graduate Degree", "50% marks"],
        link: "https://iimcat.ac.in",
      },
    ]

    console.log("Timeline API called")

    return NextResponse.json(
      {
        events: mockEvents,
        totalCount: mockEvents.length,
      },
      { status: 200 },
    )
  } catch (error) {
    console.error("Error fetching timeline:", error)
    return NextResponse.json({ error: "Failed to fetch timeline events" }, { status: 500 })
  }
}
