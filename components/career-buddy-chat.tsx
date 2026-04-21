"use client"

import { useEffect, useMemo, useRef, useState } from "react"
import type { ChangeEvent, KeyboardEvent } from "react"
import { usePathname } from "next/navigation"
import { Button } from "@/components/ui/button"
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card"
import { Input } from "@/components/ui/input"
import { ScrollArea } from "@/components/ui/scroll-area"
import { Badge } from "@/components/ui/badge"
import { Bot, MessageCircle, Send, Sparkles, User, X } from "lucide-react"

interface ChatMessage {
  id: string
  sender: "user" | "bot"
  content: string
}

const quickSuggestions = [
  "Which course is best after 12th?",
  "What jobs after B.Com?",
  "How to choose between BCA and B.Tech?",
]

function getMockResponse(question: string): string {
  const input = question.toLowerCase()

  if (input.includes("after 12") || input.includes("course")) {
    return "After 12th, the best course depends on your strengths and goals. If you enjoy problem solving, consider B.Tech or BCA. If you are interested in business and finance, B.Com or BBA can be strong options. If you want to help people directly, healthcare and allied medical programs are a good path."
  }

  if (input.includes("b.com") || input.includes("jobs")) {
    return "After B.Com, common career paths include Accountant, Financial Analyst, Tax Consultant, Banking Associate, and Auditing roles. You can also prepare for CA, CMA, or MBA to move into higher growth roles."
  }

  if (input.includes("engineering") || input.includes("b.tech") || input.includes("bca")) {
    return "If you prefer deep technical theory and core engineering domains, B.Tech is often a better fit. If you want faster entry into software and application development with lower duration and cost, BCA is a great option."
  }

  if (input.includes("career") || input.includes("guidance")) {
    return "A good career decision combines aptitude, interests, and opportunities. Start with your quiz results, shortlist 2-3 streams, then compare courses, college quality, and job outcomes before choosing."
  }

  return "Great question. Based on your profile, I suggest starting with your aptitude quiz results, then exploring matching courses and colleges. If you want, I can help you compare options step by step."
}

export function CareerBuddyChat() {
  const pathname = usePathname()
  const [isOpen, setIsOpen] = useState(false)
  const [isResponding, setIsResponding] = useState(false)
  const [input, setInput] = useState("")
  const [messages, setMessages] = useState<ChatMessage[]>([])
  const endRef = useRef<HTMLDivElement>(null)

  const shouldHide = useMemo(() => {
    return pathname === "/" || pathname === "/auth" || pathname === "/chatbot"
  }, [pathname])

  useEffect(() => {
    if (isOpen && messages.length === 0) {
      setMessages([
        {
          id: "welcome",
          sender: "bot",
          content: "Hi, I am Career Buddy. Ask me about courses, careers, and next steps.",
        },
      ])
    }
  }, [isOpen, messages.length])

  useEffect(() => {
    endRef.current?.scrollIntoView({ behavior: "smooth" })
  }, [messages, isResponding])

  const sendMessage = async (text: string) => {
    const trimmed = text.trim()
    if (!trimmed || isResponding) return

    const userMessage: ChatMessage = {
      id: `user-${Date.now()}`,
      sender: "user",
      content: trimmed,
    }

    setMessages((prev: ChatMessage[]) => [...prev, userMessage])
    setInput("")
    setIsResponding(true)

    await new Promise((resolve) => setTimeout(resolve, 700))

    const botMessage: ChatMessage = {
      id: `bot-${Date.now()}`,
      sender: "bot",
      content: getMockResponse(trimmed),
    }

    setMessages((prev: ChatMessage[]) => [...prev, botMessage])
    setIsResponding(false)
  }

  if (shouldHide) return null

  return (
    <>
      {isOpen && (
        <div className="fixed bottom-24 right-6 z-50 w-[22rem] max-w-[calc(100vw-2rem)]">
          <Card className="shadow-xl border-border">
            <CardHeader className="pb-3 border-b border-border">
              <div className="flex items-center justify-between">
                <CardTitle className="text-base flex items-center gap-2">
                  <Sparkles className="w-4 h-4 text-primary" />
                  Career Buddy
                </CardTitle>
                <Button variant="ghost" size="icon" className="h-8 w-8" onClick={() => setIsOpen(false)}>
                  <X className="w-4 h-4" />
                </Button>
              </div>
              <p className="text-xs text-foreground font-bold">Ask career questions and get quick guidance.</p>
            </CardHeader>

            <CardContent className="p-3 space-y-3">
              <ScrollArea className="h-72 pr-2">
                <div className="space-y-3">
                  {messages.map((message: ChatMessage) => (
                    <div key={message.id} className={`flex ${message.sender === "user" ? "justify-end" : "justify-start"}`}>
                      <div
                        className={`max-w-[85%] rounded-2xl px-3 py-2 text-sm leading-relaxed ${
                          message.sender === "user"
                            ? "bg-primary text-primary-foreground"
                            : "bg-muted text-foreground"
                        }`}
                      >
                        <div className="flex items-center gap-1 mb-1 opacity-75">
                          {message.sender === "user" ? <User className="w-3 h-3" /> : <Bot className="w-3 h-3" />}
                          <span className="text-[10px] uppercase tracking-wide">{message.sender}</span>
                        </div>
                        {message.content}
                      </div>
                    </div>
                  ))}

                  {isResponding && (
                    <div className="flex justify-start">
                      <div className="bg-muted text-foreground rounded-2xl px-3 py-2 text-sm">Career Buddy is typing...</div>
                    </div>
                  )}
                  <div ref={endRef} />
                </div>
              </ScrollArea>

              {messages.length <= 2 && (
                <div className="flex flex-wrap gap-2">
                  {quickSuggestions.map((suggestion) => (
                    <Badge
                      key={suggestion}
                      variant="secondary"
                      className="cursor-pointer hover:bg-secondary/80"
                      onClick={() => sendMessage(suggestion)}
                    >
                      {suggestion}
                    </Badge>
                  ))}
                </div>
              )}

              <div className="flex gap-2">
                <Input
                  value={input}
                  onChange={(event: ChangeEvent<HTMLInputElement>) => setInput(event.target.value)}
                  placeholder="Ask Career Buddy..."
                  onKeyDown={(event: KeyboardEvent<HTMLInputElement>) => {
                    if (event.key === "Enter") {
                      event.preventDefault()
                      sendMessage(input)
                    }
                  }}
                />
                <Button size="icon" onClick={() => sendMessage(input)} disabled={!input.trim() || isResponding}>
                  <Send className="w-4 h-4" />
                </Button>
              </div>
            </CardContent>
          </Card>
        </div>
      )}

      <Button
        size="icon"
        className="fixed bottom-6 right-6 z-50 h-14 w-14 rounded-full shadow-xl"
        onClick={() => setIsOpen((prev: boolean) => !prev)}
      >
        <MessageCircle className="w-6 h-6" />
        <span className="sr-only">Open Career Buddy</span>
      </Button>
    </>
  )
}
