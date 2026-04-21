export default function Loading() {
  return (
    <div className="min-h-screen page-shell">
      <div className="h-10 w-72 rounded-lg bg-muted loading-shimmer mb-6" />
      <div className="surface-card rounded-xl p-4 mb-6">
        <div className="h-10 w-full rounded-md bg-muted animate-pulse" />
      </div>
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-5">
        {Array.from({ length: 4 }).map((_, index) => (
          <div key={index} className="surface-card rounded-xl p-5 space-y-4">
            <div className="h-6 w-3/4 rounded-md bg-muted animate-pulse" />
            <div className="h-4 w-1/2 rounded-md bg-muted animate-pulse" />
            <div className="h-20 rounded-lg bg-muted loading-shimmer" />
          </div>
        ))}
      </div>
    </div>
  )
}
