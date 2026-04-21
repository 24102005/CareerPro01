"use client"

import type React from "react"

import { useState, useEffect } from "react"
import { useRouter } from "next/navigation"
import { Button } from "@/components/ui/button"
import { Input } from "@/components/ui/input"
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { useAuth } from "@/hooks/use-auth"
import { Brain, Mail, Lock, AlertCircle, User } from "lucide-react"

// Map Firebase error codes to friendly messages
function friendlyError(err: any): string {
  const code: string = err?.code ?? ""
  if (code === "auth/email-already-in-use") return "An account with this email already exists. Try signing in."
  if (code === "auth/invalid-email") return "Please enter a valid email address."
  if (code === "auth/weak-password") return "Password must be at least 6 characters long."
  if (code === "auth/user-not-found") return "No account found with this email. Please sign up first."
  if (code === "auth/wrong-password" || code === "auth/invalid-credential") return "Incorrect email or password. Please try again."
  if (code === "auth/too-many-requests") return "Too many failed attempts. Please wait a moment and try again."
  if (code === "auth/network-request-failed") return "Network error. Check your internet connection."
  return err?.message ?? "Something went wrong. Please try again."
}

export default function AuthPage() {
  const [isLogin, setIsLogin] = useState(true)
  const [name, setName] = useState("")
  const [email, setEmail] = useState("")
  const [password, setPassword] = useState("")
  const [error, setError] = useState("")
  const [loading, setLoading] = useState(false)
  const { user, signIn, signUp } = useAuth()
  const router = useRouter()

  useEffect(() => {
    if (user) {
      router.push("/dashboard")
    }
  }, [user, router])

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    setError("")
    setLoading(true)

    try {
      if (isLogin) {
        await signIn(email, password)
      } else {
        await signUp(email, password)
      }
      router.push("/dashboard")
    } catch (err: any) {
      setError(friendlyError(err))
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-background via-primary/5 to-secondary/5 dark:from-blue-950 dark:via-purple-950/20 dark:to-blue-950 flex items-center justify-center p-4">
      <div className="w-full max-w-md">
        {/* Logo and Header */}
        <div className="text-center mb-12 animate-fadeInUp">
          <div className="flex justify-center mb-6">
            <div className="w-20 h-20 bg-gradient-to-br from-blue-500 via-purple-500 to-pink-500 rounded-2xl flex items-center justify-center shadow-glow-lg">
              <Brain className="w-10 h-10 text-white" />
            </div>
          </div>
          <h1 className="text-4xl font-bold gradient-text mb-2">CareerPro</h1>
          <p className="text-foreground font-bold text-lg">{isLogin ? "Welcome Back" : "Start Your Journey"}</p>
        </div>

        <Card className="border-0 rounded-2xl shadow-lg bg-card backdrop-blur-sm border border-border/50">
          <CardHeader className="text-center pb-6 pt-8">
            <CardTitle className="text-2xl text-foreground">{isLogin ? "Sign In" : "Create Account"}</CardTitle>
            <CardDescription className="text-foreground font-bold mt-2">
              {isLogin ? "Continue your AI-powered career exploration" : "Create an account to discover your ideal career path"}
            </CardDescription>
          </CardHeader>
          <CardContent>
            <form onSubmit={handleSubmit} className="space-y-5">
              {error && (
                <div className="bg-destructive/10 border border-destructive/30 rounded-xl p-4 flex gap-3">
                  <AlertCircle className="h-5 w-5 text-destructive flex-shrink-0 mt-0.5" />
                  <p className="text-destructive text-sm font-medium">{error}</p>
                </div>
              )}

              {/* Name field — sign-up only */}
              {!isLogin && (
                <div className="space-y-2">
                  <label className="text-sm font-semibold text-foreground">Full Name</label>
                  <div className="relative group">
                    <User className="absolute left-4 top-1/2 -translate-y-1/2 h-5 w-5 text-primary/40 group-focus-within:text-primary transition-colors" />
                    <Input
                      type="text"
                      placeholder="Your full name"
                      value={name}
                      onChange={(e) => setName(e.target.value)}
                      className="pl-12 h-12 rounded-xl border-border/40 bg-muted/30 focus:bg-background focus:border-primary/50 font-medium text-foreground placeholder:text-muted-foreground/50"
                      required={!isLogin}
                    />
                  </div>
                </div>
              )}

              <div className="space-y-2">
                <label className="text-sm font-semibold text-foreground">Email Address</label>
                <div className="relative group">
                  <Mail className="absolute left-4 top-1/2 -translate-y-1/2 h-5 w-5 text-primary/40 group-focus-within:text-primary transition-colors" />
                  <Input
                    type="email"
                    placeholder="you@example.com"
                    value={email}
                    onChange={(e) => setEmail(e.target.value)}
                    className="pl-12 h-12 rounded-xl border-border/40 bg-muted/30 focus:bg-background focus:border-primary/50 focus:shadow-sm font-medium text-foreground placeholder:text-muted-foreground/50"
                    required
                  />
                </div>
              </div>

              <div className="space-y-2">
                <label className="text-sm font-semibold text-foreground">Password</label>
                <div className="relative group">
                  <Lock className="absolute left-4 top-1/2 -translate-y-1/2 h-5 w-5 text-primary/40 group-focus-within:text-primary transition-colors" />
                  <Input
                    type="password"
                    placeholder="••••••••"
                    value={password}
                    onChange={(e) => setPassword(e.target.value)}
                    className="pl-12 h-12 rounded-xl border-border/40 bg-muted/30 focus:bg-background focus:border-primary/50 focus:shadow-sm font-medium text-foreground placeholder:text-muted-foreground/50"
                    required
                  />
                </div>
              </div>

              <Button 
                type="submit" 
                className="w-full h-12 text-base font-semibold rounded-xl bg-gradient-to-r from-blue-500 to-purple-600 text-white hover:shadow-lg hover:shadow-purple-500/30 transition-all duration-200" 
                disabled={loading}
              >
                {loading ? (
                  <>
                    <div className="animate-spin rounded-full h-4 w-4 border-2 border-white/30 border-t-white mr-2"></div>
                    Please wait...
                  </>
                ) : isLogin ? "Sign In" : "Create Account"}
              </Button>
            </form>

            <div className="mt-7 text-center">
              <p className="text-foreground font-bold text-sm">
                {isLogin ? "Don't have an account?" : "Already have an account?"}
                <button
                  type="button"
                  onClick={() => {
                    setIsLogin(!isLogin)
                    setError("")
                  }}
                  className="ml-2 font-semibold text-primary hover:text-secondary transition-colors"
                >
                  {isLogin ? "Sign up" : "Sign in"}
                </button>
              </p>
            </div>
          </CardContent>
        </Card>

        <p className="mt-6 text-center text-xs text-muted-foreground">
          By continuing, you agree to our Terms of Service and Privacy Policy.
        </p>
      </div>
    </div>
  )
}
