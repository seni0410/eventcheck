import { useEffect, useState } from 'react'

function Loading() {
  const [slow, setSlow] = useState(false)

  useEffect(() => {
    const timer = setTimeout(() => setSlow(true), 4000)
    return () => clearTimeout(timer)
  }, [])

  return (
    <div role="status" className="space-y-4">
      <p className={slow ? 'text-slate' : 'sr-only'}>
        {slow ? 'Le serveur se réveille, patientez…' : 'Chargement…'}
      </p>
      {[0, 1, 2].map((id) => (
        <div
          key={id}
          className="bg-mist h-32 rounded-2xl motion-safe:animate-pulse"
        />
      ))}
    </div>
  )
}

export default Loading
