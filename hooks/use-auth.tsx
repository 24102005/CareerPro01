"use client"

import type React from "react"

import { useState, useEffect, createContext, useContext } from "react"
import {
  onAuthStateChanged,
  signInWithEmailAndPassword,
  createUserWithEmailAndPassword,
  signOut,
  type User,
} from "firebase/auth"
import { auth } from "@/lib/firebase"

export interface AppUser {
  uid: string
  email: string
}

interface AuthContextType {
  user: AppUser | null
  loading: boolean
  signIn: (email: string, password: string) => Promise<void>
  signUp: (email: string, password: string) => Promise<void>
  logout: () => Promise<void>
}

const AuthContext = createContext<AuthContextType | undefined>(undefined)

export function useAuth() {
  const context = useContext(AuthContext)
  if (context === undefined) {
    throw new Error("useAuth must be used within an AuthProvider")
  }
  return context
}

// ─── helpers ────────────────────────────────────────────────────────────────

const toAppUser = (firebaseUser: User): AppUser => ({
  uid: firebaseUser.uid,
  email: firebaseUser.email ?? "",
})

// ─── Provider ───────────────────────────────────────────────────────────────

export function AuthProvider({ children }: { children: React.ReactNode }) {
  const [user, setUser] = useState<AppUser | null>(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    // ── Firebase mode ──────────────────────────────────────────────────────
    if (auth) {
      const unsubscribe = onAuthStateChanged(auth, (firebaseUser) => {
        setUser(firebaseUser ? toAppUser(firebaseUser) : null)
        setLoading(false)
      })
      return unsubscribe
    }

    // ── Demo / fallback mode (no Firebase config) ──────────────────────────
    const saved =
      typeof window !== "undefined"
        ? localStorage.getItem("careerpro-demo-user")
        : null
    if (saved) {
      try {
        setUser(JSON.parse(saved))
      } catch {
        setUser({ uid: "demo-user", email: "demo@careerpro.local" })
      }
    } else {
      setUser({ uid: "demo-user", email: "demo@careerpro.local" })
    }
    setLoading(false)
  }, [])

  // ── signIn ────────────────────────────────────────────────────────────────
  const signIn = async (email: string, password: string) => {
    if (auth) {
      const credential = await signInWithEmailAndPassword(auth, email, password)
      setUser(toAppUser(credential.user))
      return
    }
    // Demo fallback
    const demoUser: AppUser = { uid: "demo-user", email }
    localStorage.setItem("careerpro-demo-user", JSON.stringify(demoUser))
    setUser(demoUser)
  }

  // ── signUp ────────────────────────────────────────────────────────────────
  const signUp = async (email: string, password: string) => {
    if (auth) {
      const credential = await createUserWithEmailAndPassword(auth, email, password)
      setUser(toAppUser(credential.user))
      return
    }
    // Demo fallback
    const demoUser: AppUser = { uid: "demo-user", email }
    localStorage.setItem("careerpro-demo-user", JSON.stringify(demoUser))
    setUser(demoUser)
  }

  // ── logout ────────────────────────────────────────────────────────────────
  const logout = async () => {
    if (auth) {
      await signOut(auth)
      setUser(null)
      return
    }
    // Demo fallback
    localStorage.removeItem("careerpro-demo-user")
    setUser({ uid: "demo-user", email: "demo@careerpro.local" })
  }

  return (
    <AuthContext.Provider value={{ user, loading, signIn, signUp, logout }}>
      {children}
    </AuthContext.Provider>
  )
}
