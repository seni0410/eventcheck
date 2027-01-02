import { Link, useLocation, useParams } from 'react-router-dom'
import { getErrorMessage } from '../api/errors'
import { getEvent } from '../api/events'
import { getMyTickets } from '../api/tickets'
import AppLayout from '../components/AppLayout'
import ErrorBanner from '../components/ErrorBanner'
import Icon from '../components/Icon'
import Loading from '../components/Loading'
import WeatherBlock from '../components/WeatherBlock'
import { useFetch } from '../hooks/useFetch'
import { useAuthStore } from '../store/authStore'

async function getEventAndTicket(id) {
  const [event, tickets] = await Promise.all([getEvent(id), getMyTickets()])
  return { event, ticket: tickets.find((t) => t.event_id === event.id) }
}

function BookingPanel({ event, ticket }) {
  const { state } = useLocation()
  const full = event.categories.every((c) => c.sold >= c.quota)

  if (ticket) {
    return (
      <>
        <p role="status" className="font-bold">
          {state?.booked ? 'Place réservée ! ' : ''}Vous avez un billet pour cet
          événement.
        </p>
        <Link
          to={`/mes-billets/${ticket.id}`}
          className="text-primary inline-block py-3 font-bold"
        >
          Voir mon billet
        </Link>
      </>
    )
  }
  if (full) return <p className="font-bold">Complet</p>

  return (
    <>
      <p className="text-slate mb-4">
        Un seul billet par personne et par événement.
      </p>
      <Link
        to={`/evenements/${event.id}/reserver`}
        className="bg-primary text-surface hover:bg-primary-hover flex min-h-12 items-center justify-center rounded-lg font-bold"
      >
        Réserver ma place
      </Link>
    </>
  )
}

function EventDetail({ id }) {
  const { status, data, error } = useFetch(getEventAndTicket, id)
  const role = useAuthStore((state) => state.user?.role)

  if (status === 'loading') return <Loading />
  if (status === 'error') {
    const notFound = [404, 422].includes(error.response?.status)
    return (
      <ErrorBanner>
        {notFound ? 'Événement introuvable.' : getErrorMessage(error)}
      </ErrorBanner>
    )
  }

  const { event, ticket } = data
  const date = new Date(event.starts_at).toLocaleString('fr-FR', {
    dateStyle: 'full',
    timeStyle: 'short',
  })

  return (
    <div className="grid items-start gap-6 lg:grid-cols-12">
      <div className="min-w-0 space-y-6 wrap-anywhere lg:col-span-8">
        <header className="border-line bg-surface space-y-3 rounded-2xl border p-6">
          <h1>{event.title}</h1>
          <p className="text-slate flex gap-3">
            <Icon name="calendar" /> {date}
          </p>
          <p className="text-slate flex gap-3">
            <Icon name="pin" /> {event.location}
          </p>
        </header>
        <WeatherBlock event={event} />
        {event.description && (
          <section>
            <h2 className="mb-2">Description</h2>
            <p className="text-slate">{event.description}</p>
          </section>
        )}
        <section>
          <h2 className="mb-3">Catégories</h2>
          <ul className="divide-line border-line bg-surface divide-y rounded-2xl border px-4">
            {event.categories.map((category) => {
              const remaining = category.quota - category.sold
              return (
                <li
                  key={category.id}
                  className="flex justify-between gap-2 py-3"
                >
                  <span className="font-bold">{category.name}</span>
                  <span className="text-slate">
                    {remaining > 0
                      ? `Places restantes : ${remaining}`
                      : 'Complet'}
                  </span>
                </li>
              )
            })}
          </ul>
        </section>
      </div>
      {role === 'PARTICIPANT' && (
        <aside className="border-line bg-surface rounded-2xl border p-6 lg:col-span-4">
          <BookingPanel event={event} ticket={ticket} />
        </aside>
      )}
    </div>
  )
}

function EventDetailPage() {
  const { id } = useParams()

  return (
    <AppLayout>
      <Link
        to="/evenements"
        className="text-primary mb-4 inline-flex min-h-12 items-center font-bold"
      >
        ← Retour aux événements
      </Link>
      <EventDetail key={id} id={id} />
    </AppLayout>
  )
}

export default EventDetailPage
