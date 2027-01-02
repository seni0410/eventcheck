import { QRCodeSVG } from 'qrcode.react'
import { Link, useParams } from 'react-router-dom'
import { getErrorMessage } from '../api/errors'
import { getTicketsWithEvents } from '../api/myTickets'
import { getTicketToken } from '../api/tickets'
import AppLayout from '../components/AppLayout'
import ErrorBanner from '../components/ErrorBanner'
import Loading from '../components/Loading'
import StatusBadge from '../components/StatusBadge'
import { useFetch } from '../hooks/useFetch'

async function getTicket(id) {
  const [tickets, token] = await Promise.all([
    getTicketsWithEvents(),
    getTicketToken(id),
  ])
  return { ticket: tickets.find((t) => t.id === Number(id)), token }
}

function Ticket({ id }) {
  const { status, data, error } = useFetch(getTicket, id)

  if (status === 'loading') return <Loading />
  if (status === 'error')
    return <ErrorBanner>{getErrorMessage(error)}</ErrorBanner>

  const { ticket, token } = data
  const date = new Date(ticket.event.starts_at).toLocaleString('fr-FR', {
    dateStyle: 'full',
    timeStyle: 'short',
  })

  return (
    <article className="border-line bg-surface rounded-2xl border">
      <div className="space-y-2 p-6 wrap-anywhere">
        <h1>{ticket.event.title}</h1>
        <p className="text-slate">{date}</p>
        <p className="text-slate">{ticket.event.location}</p>
        <p className="font-bold">{ticket.category?.name}</p>
        <StatusBadge status={ticket.status} />
      </div>
      <div className="border-line relative border-t-2 border-dashed">
        <span
          aria-hidden="true"
          className="bg-paper absolute -top-2 -left-2 size-4 rounded-full"
        />
        <span
          aria-hidden="true"
          className="bg-paper absolute -top-2 -right-2 size-4 rounded-full"
        />
      </div>
      <div className="flex flex-col items-center gap-4 p-4 text-center">
        {/* Le QR contient exactement le jeton signé par l'API */}
        <QRCodeSVG
          value={token}
          size={260}
          marginSize={4}
          level="M"
          title="QR code du billet"
          className="h-auto max-w-full"
        />
        <p className="text-slate">
          Montez la luminosité de votre écran à l’entrée.
        </p>
      </div>
    </article>
  )
}

function TicketPage() {
  const { ticketId } = useParams()

  return (
    <AppLayout>
      <div className="mx-auto max-w-md">
        <Link
          to="/mes-billets"
          className="text-primary mb-4 inline-flex min-h-12 items-center font-bold"
        >
          ← Retour à mes billets
        </Link>
        <Ticket key={ticketId} id={ticketId} />
      </div>
    </AppLayout>
  )
}

export default TicketPage
