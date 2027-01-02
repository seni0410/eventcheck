import { Link } from 'react-router-dom'
import Icon from './Icon'

// Carte en forme de billet : talon jaune, pointillés et deux encoches
function EventCard({ event }) {
  const date = new Date(event.starts_at)
  const day = date.toLocaleDateString('fr-FR', { day: '2-digit' })
  const month = date.toLocaleDateString('fr-FR', { month: 'short' })
  const time = date.toLocaleTimeString('fr-FR', {
    hour: '2-digit',
    minute: '2-digit',
  })

  return (
    <article className="border-line bg-surface relative grid h-full min-h-32 grid-cols-[80px_minmax(0,1fr)] rounded-2xl border">
      <time
        dateTime={event.starts_at}
        className="border-line bg-ticket grid place-content-center rounded-l-2xl border-r-2 border-dashed text-center"
      >
        <span className="font-display block text-[30px] font-bold">{day}</span>
        <span className="block text-sm font-bold">{month}</span>
      </time>
      <div className="min-w-0 p-4 wrap-anywhere">
        <h2 className="!text-xl">
          <Link
            to={`/evenements/${event.id}`}
            className="after:absolute after:inset-0 after:rounded-2xl"
          >
            {event.title}
          </Link>
        </h2>
        <p className="text-slate mt-2 flex items-center gap-2">
          <Icon name="clock" size={16} /> {time}
        </p>
        <p className="text-slate flex items-center gap-2">
          <Icon name="pin" size={16} /> {event.location}
        </p>
      </div>
      <span
        aria-hidden="true"
        className="bg-paper absolute -top-2 left-[71px] size-4 rounded-full"
      />
      <span
        aria-hidden="true"
        className="bg-paper absolute -bottom-2 left-[71px] size-4 rounded-full"
      />
    </article>
  )
}

export default EventCard
