"use client"

import Link from "next/link"
import { usePathname } from "next/navigation"
import { Button } from "@/components/ui/button"
import { useAuth } from "@/hooks/use-auth"
import { useLanguage } from "@/hooks/use-language"
import {
  BookOpen,
  Brain,
  MapPin,
  Calendar,
  MessageCircle,
  LayoutDashboard,
  LogOut,
  Menu,
  X,
  Settings,
} from "lucide-react"
import { useState } from "react"
import { ThemeToggle } from "@/components/theme-toggle"
import { NotificationBell } from "@/components/notification-bell" // Added notification bell

export function Navigation() {
  const pathname = usePathname()
  const { user, logout } = useAuth()
  const { t } = useLanguage()
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false)

  const navItems = [
    { href: "/dashboard", label: t("dashboard"), icon: LayoutDashboard },
    { href: "/quiz", label: t("quiz"), icon: BookOpen },
    { href: "/recommendations", label: t("recommendations"), icon: Brain },
    { href: "/colleges", label: t("colleges"), icon: MapPin },
    { href: "/timeline", label: t("timeline"), icon: Calendar },
    { href: "/chatbot", label: t("chatbot"), icon: MessageCircle },
    { href: "/settings", label: t("settings"), icon: Settings },
  ]

  if (!user) return null

  return (
    <nav className="sticky top-0 z-50 border-b border-border/50 backdrop-blur-xl bg-background/80 dark:bg-gradient-to-r dark:from-blue-950/50 dark:to-purple-950/50">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex justify-between items-center h-16">
          {/* Logo */}
          <Link href="/dashboard" className="flex items-center space-x-2 group">
            <div className="w-10 h-10 bg-gradient-to-br from-blue-500 via-purple-500 to-pink-500 rounded-xl flex items-center justify-center shadow-lg group-hover:shadow-purple-500/50 transition-all">
              <Brain className="w-6 h-6 text-white" />
            </div>
            <span className="font-bold text-xl gradient-text hidden sm:inline">CareerPro</span>
          </Link>

          {/* Desktop Navigation */}
          <div className="hidden md:flex items-center space-x-1 flex-1 justify-center px-4">
            {navItems.map((item) => {
              const Icon = item.icon
              const isActive = pathname === item.href
              return (
                <Link key={item.href} href={item.href}>
                  <Button
                    size="sm"
                    className={`flex items-center space-x-1 transition-all duration-200 rounded-lg font-medium ${
                      isActive
                        ? 'bg-gradient-to-r from-blue-500 to-purple-600 text-white shadow-lg shadow-purple-500/30'
                        : 'text-foreground hover:bg-primary/10 hover:text-primary'
                    }`}
                    variant="ghost"
                  >
                    <Icon className="w-4 h-4" />
                    <span className="hidden lg:inline text-sm">{item.label}</span>
                  </Button>
                </Link>
              )
            })}
          </div>

          {/* Right side items */}
          <div className="hidden md:flex items-center space-x-1">
            <NotificationBell />
            <ThemeToggle />
            <Button
              variant="ghost"
              size="sm"
              onClick={logout}
              className="flex items-center space-x-1 text-destructive hover:text-destructive hover:bg-destructive/10 rounded-lg transition-all font-medium"
            >
              <LogOut className="w-4 h-4" />
              <span className="hidden lg:inline text-sm">{t("logout")}</span>
            </Button>
          </div>

          {/* Mobile menu button */}
          <div className="flex items-center space-x-1 md:hidden">
            <NotificationBell />
            <ThemeToggle />
            <Button variant="ghost" size="sm" onClick={() => setMobileMenuOpen(!mobileMenuOpen)}>
              {mobileMenuOpen ? <X className="w-5 h-5" /> : <Menu className="w-5 h-5" />}
            </Button>
          </div>
        </div>

        {/* Mobile Navigation */}
        {mobileMenuOpen && (
          <div className="md:hidden py-4 border-t border-border/50 animate-slideInRight">
            <div className="flex flex-col space-y-2">
              {navItems.map((item) => {
                const Icon = item.icon
                const isActive = pathname === item.href
                return (
                  <Link key={item.href} href={item.href}>
                    <Button
                      size="sm"
                      className={`w-full justify-start flex items-center space-x-2 transition-all ${
                        isActive
                          ? 'bg-gradient-to-r from-blue-500 to-purple-600 text-white'
                          : 'text-foreground hover:bg-primary/10'
                      }`}
                      variant="ghost"
                      onClick={() => setMobileMenuOpen(false)}
                    >
                      <Icon className="w-4 h-4" />
                      <span className="font-medium">{item.label}</span>
                    </Button>
                  </Link>
                )
              })}
              <Button
                variant="ghost"
                size="sm"
                onClick={() => {
                  logout()
                  setMobileMenuOpen(false)
                }}
                className="w-full justify-start flex items-center space-x-2 text-destructive hover:bg-destructive/10 font-medium"
              >
                <LogOut className="w-4 h-4" />
                <span>{t("logout")}</span>
              </Button>
            </div>
          </div>
        )}
      </div>
    </nav>
  )
}
