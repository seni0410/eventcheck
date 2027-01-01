import { useEffect, useState } from 'react'
import Icon from './Icon'

// Affiché seulement pendant l'envoi : le minuteur repart à chaque essai
function Waiting() {
  const [slow, setSlow] = useState(false)

  useEffect(() => {
    const timer = setTimeout(() => setSlow(true), 4000)
    return () => clearTimeout(timer)
  }, [])

  return (
    <span role="status">
      {slow ? 'Le serveur se réveille, patientez…' : 'Patientez…'}
    </span>
  )
}

function SubmitButton({ loading, children }) {
  return (
    <button
      type="submit"
      disabled={loading}
      className="bg-primary text-surface hover:bg-primary-hover disabled:bg-mist disabled:text-slate flex min-h-12 w-full cursor-pointer items-center justify-center gap-2 rounded-lg font-bold disabled:cursor-not-allowed"
    >
      {loading ? <Waiting /> : children}
      {!loading && <Icon name="arrow" size={18} />}
    </button>
  )
}

export default SubmitButton
