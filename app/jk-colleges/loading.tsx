export default function Loading() {
  return (
    <div className="min-h-screen page-shell">
      <div className="h-10 w-96 rounded-lg bg-muted loading-shimmer mb-6" />
      <div className="surface-card rounded-xl p-4 mb-6">
        <div className="grid grid-cols-1 md:grid-cols-3 gap-3">
          {Array.from({ length: 3 }).map((_, index) => (
            <div key={index} className="h-10 rounded-md bg-muted animate-pulse" />
          ))}
        </div>
      </div>
      <div className="space-y-5">
        {Array.from({ length: 3 }).map((_, index) => (
          <div key={index} className="surface-card rounded-xl p-5 space-y-4">
            <div className="h-6 w-2/3 rounded-md bg-muted animate-pulse" />
            <div className="h-4 w-1/2 rounded-md bg-muted animate-pulse" />
            <div className="h-24 rounded-lg bg-muted loading-shimmer" />
          </div>
        ))}
      </div>
    </div>
  )
}
