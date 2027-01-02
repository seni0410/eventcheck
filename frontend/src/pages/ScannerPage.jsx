import { useCallback, useRef, useState } from 'react'
import { Link, useParams } from 'react-router-dom'
import { getErrorMessage } from '../api/errors'
import { getEvent } from '../api/events'
import { scanTicket } from '../api/scan'
import CameraReader from '../components/CameraReader'
import ErrorBanner from '../components/ErrorBanner'
import Loading from '../components/Loading'
import ScanResult from '../components/ScanResult'
import { useFetch } from '../hooks/useFetch'
import { useAuthStore } from '../store/authStore'

// Heures des entrées validées sur cet appareil : l'API ne les renvoie pas encore
const firstScans = new Map()

function formatTime(value) {
  if (!value) return ''
  return new Date(value).toLocaleTimeString('fr-FR', {
    hour: '2-digit',
    minute: '2-digit',
  })
}

function Scanner({ eventId }) {
  const [token, setToken] = useState('')
  const [camera, setCamera] = useState(false)
  const [outcome, setOutcome] = useState(null)
  const [error, setError] = useState('')
  const [sending, setSending] = useState(false)
  const busy = useRef(false)

  const check = useCallback(
    async (value) => {
      if (busy.current) return
      busy.current = true
      setSending(true)
      setCamera(false)
      setError('')
      try {
        const data = await scanTicket(eventId, value.trim())
        if (data.result === 'VALID') {
          firstScans.set(data.ticket_id, data.scanned_at)
        }
        const usedAt = data.used_at ?? firstScans.get(data.ticket_id)
        setOutcome({
          result: data.result,
          time: data.result === 'ALREADY_USED' ? formatTime(usedAt) : '',
        })
        navigator.vibrate?.(data.result === 'VALID' ? 100 : [200, 100, 200])
        setToken('')
      } catch (err) {
        setError(
          `Vérification impossible : ne pas considérer le billet comme validé. ${getErrorMessage(err)}`,
        )
      }
      setSending(false)
      busy.current = false
    },
    [eventId],
  )

  const cameraFailed = useCallback(() => {
    setCamera(false)
    setError('Caméra inaccessible. Autorisez-la ou collez le code du billet.')
  }, [])

  if (outcome) {
    return <ScanResult {...outcome} onNext={() => setOutcome(null)} />
  }

  return (
    <div className="space-y-4">
      {error && <ErrorBanner>{error}</ErrorBanner>}
      {camera && <CameraReader onRead={check} onFail={cameraFailed} />}
      <button
        type="button"
        onClick={() => setCamera(!camera)}
        disabled={sending}
        className="bg-primary text-surface min-h-14 w-full cursor-pointer rounded-lg font-bold"
      >
        {camera ? 'Arrêter la caméra' : 'Scanner avec la caméra'}
      </button>
      <form
        onSubmit={(e) => {
          e.preventDefault()
          check(token)
        }}
        className="border-line bg-surface space-y-3 rounded-2xl border p-4"
      >
        <label className="block">
          <span className="mb-2 block font-bold">
            Ou collez le code du billet
          </span>
          <input
            required
            value={token}
            onChange={(e) => setToken(e.target.value)}
            autoComplete="off"
            className="border-field-border min-h-12 w-full rounded-lg border px-4"
          />
        </label>
        <button
          type="submit"
          disabled={sending}
          className="border-primary text-primary min-h-12 w-full cursor-pointer rounded-lg border font-bold"
        >
          {sending ? 'Vérification…' : 'Vérifier'}
        </button>
      </form>
    </div>
  )
}

function OwnedScanner({ id }) {
  const { status, data: event, error } = useFetch(getEvent, id)
  const userId = useAuthStore((state) => state.user?.id)

  if (status === 'loading') return <Loading />
  if (status === 'error') {
    return <ErrorBanner>{getErrorMessage(error)}</ErrorBanner>
  }
  if (event.organizer_id !== userId) {
    return (
      <ErrorBanner>
        Cet événement appartient à un autre organisateur.
      </ErrorBanner>
    )
  }

  return (
    <>
      <h1 className="mb-4 wrap-anywhere">{event.title}</h1>
      <Scanner eventId={event.id} />
    </>
  )
}

function ScannerPage() {
  const { id } = useParams()

  return (
    <main className="mx-auto max-w-md p-4">
      <Link
        to="/organisateur/evenements"
        className="text-primary mb-2 inline-flex min-h-12 items-center font-bold"
      >
        ← Quitter
      </Link>
      <OwnedScanner key={id} id={id} />
    </main>
  )
}

export default ScannerPage
