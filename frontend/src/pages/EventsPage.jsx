import { useState } from 'react'
import { getEvents } from '../api/events'
import { getErrorMessage } from '../api/errors'
import AppLayout from '../components/AppLayout'
import ErrorBanner from '../components/ErrorBanner'
import EventCard from '../components/EventCard'
import Loading from '../components/Loading'
import { useFetch } from '../hooks/useFetch'

// L'API renvoie tous les événements : on garde ceux à venir
async function getUpcomingEvents() {
  const events = await getEvents()
  return events.filter((event) => new Date(event.starts_at) >= new Date())
}

function EventList({ onRetry }) {
  const { status, data, error } = useFetch(getUpcomingEvents)

  if (status === 'loading') return <Loading />
  if (status === 'error') {
    return (
      <>
        <ErrorBanner>{getErrorMessage(error)}</ErrorBanner>
        <button
          type="button"
          onClick={onRetry}
          className="bg-primary text-surface min-h-12 cursor-pointer rounded-lg px-4 font-bold"
        >
          Réessayer
        </button>
      </>
    )
  }
  if (data.length === 0)
    return <p>Aucun événement pour le moment. Revenez bientôt.</p>

  return (
    <ul className="grid gap-4 md:grid-cols-2 lg:grid-cols-3 lg:gap-6">
      {data.map((event) => (
        <li key={event.id}>
          <EventCard event={event} />
        </li>
      ))}
    </ul>
  )
}

function EventsPage() {
  const [attempt, setAttempt] = useState(0)

  return (
    <AppLayout>
      <div className="border-line bg-mist mb-6 rounded-2xl border p-6">
        <h1>Événements à venir</h1>
        <p className="text-slate mt-2">
          Découvrez les prochains rendez-vous des clubs étudiants.
        </p>
      </div>
      <EventList key={attempt} onRetry={() => setAttempt(attempt + 1)} />
    </AppLayout>
  )
}

export default EventsPage
