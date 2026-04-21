import type React from "react"
import type { Metadata } from "next"
import { GeistSans } from "geist/font/sans"
import { GeistMono } from "geist/font/mono"
import { Analytics } from "@vercel/analytics/next"
import { ThemeProvider } from "@/components/theme-provider"
import { Providers } from "@/components/providers"
import { CareerBuddyChat } from "@/components/career-buddy-chat"
import "./globals.css"

export const metadata: Metadata = {
  title: "CareerPro - Your Path to Success",
  description: "AI-powered career guidance platform for students",
  generator: "",
}

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode
}>) {
  return (
    <html lang="en" suppressHydrationWarning>
      <body className={`font-sans ${GeistSans.variable} ${GeistMono.variable}`}>
        <ThemeProvider attribute="class" defaultTheme="system" enableSystem disableTransitionOnChange>
          <Providers>{children}</Providers>
          <CareerBuddyChat />
        </ThemeProvider>
        <Analytics />
      </body>
    </html>
  )
}
