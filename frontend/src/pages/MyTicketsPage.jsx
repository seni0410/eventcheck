import { Link } from 'react-router-dom'
import { getErrorMessage } from '../api/errors'
import { getTicketsWithEvents } from '../api/myTickets'
import AppLayout from '../components/AppLayout'
import ErrorBanner from '../components/ErrorBanner'
import Loading from '../components/Loading'
import StatusBadge from '../components/StatusBadge'
import { useFetch } from '../hooks/useFetch'

function TicketList() {
  const { status, data, error } = useFetch(getTicketsWithEvents)

  if (status === 'loading') return <Loading />
  if (status === 'error')
    return <ErrorBanner>{getErrorMessage(error)}</ErrorBanner>
  if (data.length === 0) {
    return (
      <p>
        Vous n’avez pas encore de billet.{' '}
        <Link
          to="/evenements"
          className="text-primary inline-block py-3 font-bold"
        >
          Voir les événements
        </Link>
      </p>
    )
  }

  // Les billets valides d'abord
  const sorted = [...data].sort(
    (a, b) => (a.status === 'USED') - (b.status === 'USED'),
  )

  return (
    <ul className="grid gap-4 md:grid-cols-2">
      {sorted.map((ticket) => (
        <li key={ticket.id}>
          <Link
            to={`/mes-billets/${ticket.id}`}
            className="border-line bg-surface block h-full space-y-1 rounded-2xl border p-4 wrap-anywhere"
          >
            <h2 className="!text-xl">{ticket.event?.title}</h2>
            <p className="text-slate">{ticket.category?.name}</p>
            <StatusBadge status={ticket.status} />
          </Link>
        </li>
      ))}
    </ul>
  )
}

function MyTicketsPage() {
  return (
    <AppLayout>
      <h1 className="mb-6">Mes billets</h1>
      <TicketList />
    </AppLayout>
  )
}

export default MyTicketsPage
