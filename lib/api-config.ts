const DEFAULT_BACKEND_URL = "http://localhost:8000"

function stripTrailingSlash(url: string): string {
  return url.endsWith("/") ? url.slice(0, -1) : url
}

export function getBackendUrl(): string {
  const envUrl = process.env.NEXT_PUBLIC_BACKEND_URL?.trim()
  const localOverride =
    typeof window !== "undefined" ? window.localStorage.getItem("careerpro-backend-url")?.trim() : undefined

  return stripTrailingSlash(localOverride || envUrl || DEFAULT_BACKEND_URL)
}
