import { Link } from 'react-router-dom'
import { getErrorMessage } from '../api/errors'
import { getEvents } from '../api/events'
import AppLayout from '../components/AppLayout'
import ErrorBanner from '../components/ErrorBanner'
import Loading from '../components/Loading'
import { useFetch } from '../hooks/useFetch'
import { useAuthStore } from '../store/authStore'

function MyEvents() {
  const { status, data, error } = useFetch(getEvents)
  const userId = useAuthStore((state) => state.user?.id)

  if (status === 'loading') return <Loading />
  if (status === 'error') {
    return <ErrorBanner>{getErrorMessage(error)}</ErrorBanner>
  }

  const events = data.filter((event) => event.organizer_id === userId)
  if (events.length === 0) return <p>Vous n’avez pas encore d’événement.</p>

  return (
    <ul className="grid gap-4 md:grid-cols-2">
      {events.map((event) => (
        <li
          key={event.id}
          className="border-line bg-surface space-y-3 rounded-2xl border p-4 wrap-anywhere"
        >
          <h2 className="!text-xl">{event.title}</h2>
          <p className="text-slate">
            {new Date(event.starts_at).toLocaleString('fr-FR', {
              dateStyle: 'long',
              timeStyle: 'short',
            })}
            {' · '}
            {event.location}
          </p>
          <Link
            to={`/organisateur/evenements/${event.id}/scanner`}
            className="bg-primary text-surface flex min-h-12 items-center justify-center rounded-lg font-bold"
          >
            Scanner
          </Link>
        </li>
      ))}
    </ul>
  )
}

function OrganizerEventsPage() {
  return (
    <AppLayout>
      <h1 className="mb-6">Mes événements</h1>
      <MyEvents />
    </AppLayout>
  )
}

export default OrganizerEventsPage
