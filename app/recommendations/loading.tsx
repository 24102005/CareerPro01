export default function Loading() {
  return (
    <div className="min-h-screen page-shell">
      <div className="h-10 w-80 rounded-lg bg-muted loading-shimmer mb-6" />
      <div className="surface-card rounded-xl p-5 mb-6 space-y-3">
        <div className="h-5 w-40 rounded-md bg-muted animate-pulse" />
        <div className="h-8 w-56 rounded-md bg-muted loading-shimmer" />
      </div>
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-5">
        {Array.from({ length: 6 }).map((_, index) => (
          <div key={index} className="surface-card rounded-xl p-5 space-y-4">
            <div className="h-6 w-2/3 rounded-md bg-muted animate-pulse" />
            <div className="h-4 w-full rounded-md bg-muted animate-pulse" />
            <div className="h-16 rounded-lg bg-muted loading-shimmer" />
          </div>
        ))}
      </div>
    </div>
  )
}
