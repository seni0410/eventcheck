import { useState } from 'react'
import { Link, useNavigate, useParams } from 'react-router-dom'
import { getErrorMessage } from '../api/errors'
import { getEvent } from '../api/events'
import { bookTicket } from '../api/tickets'
import AppLayout from '../components/AppLayout'
import ErrorBanner from '../components/ErrorBanner'
import Loading from '../components/Loading'
import { useFetch } from '../hooks/useFetch'

function ReservationForm({ initialEvent }) {
  const navigate = useNavigate()
  const [event, setEvent] = useState(initialEvent)
  const [categoryId, setCategoryId] = useState(null)
  const [error, setError] = useState(null)
  const [sending, setSending] = useState(false)
  const alreadyBooked = error?.response?.data?.code === 'ALREADY_BOOKED'

  async function handleSubmit(e) {
    e.preventDefault()
    setError(null)
    setSending(true)
    try {
      await bookTicket(event.id, categoryId)
      navigate(`/evenements/${event.id}`, {
        replace: true,
        state: { booked: true },
      })
    } catch (err) {
      setError(err)
      // La catégorie s'est remplie entre-temps : on rafraîchit les places
      if (err.response?.data?.code === 'SOLD_OUT') {
        setCategoryId(null)
        await getEvent(event.id).then(setEvent, () => {})
      }
      setSending(false)
    }
  }

  return (
    <form onSubmit={handleSubmit} className="space-y-4">
      <h1 className="wrap-anywhere">{event.title}</h1>
      {error && <ErrorBanner>{getErrorMessage(error)}</ErrorBanner>}
      <fieldset className="space-y-3">
        <legend className="mb-2 font-bold">Choisissez votre catégorie</legend>
        {event.categories.map((category) => {
          const remaining = category.quota - category.sold
          const full = remaining <= 0
          return (
            <label
              key={category.id}
              className={`has-focus-visible:outline-primary flex min-h-14 items-center gap-3 rounded-2xl border p-4 has-focus-visible:outline-3 ${categoryId === category.id ? 'border-primary bg-mist' : 'border-field-border bg-surface'} ${full ? 'text-slate' : 'cursor-pointer'}`}
            >
              <input
                type="radio"
                name="category"
                checked={categoryId === category.id}
                disabled={full}
                onChange={() => setCategoryId(category.id)}
              />
              <span className="flex-1 font-bold">{category.name}</span>
              <span className="text-slate">
                {full ? 'Complet' : `Places restantes : ${remaining}`}
              </span>
            </label>
          )
        })}
      </fieldset>
      <p className="text-slate">
        Un seul billet par personne et par événement.
      </p>
      {alreadyBooked ? (
        <Link
          to={`/evenements/${event.id}`}
          className="text-primary inline-block py-3 font-bold"
        >
          Retour à l’événement
        </Link>
      ) : (
        <button
          type="submit"
          disabled={categoryId === null || sending}
          className="bg-primary text-surface disabled:bg-mist disabled:text-slate min-h-12 w-full cursor-pointer rounded-lg font-bold disabled:cursor-not-allowed"
        >
          {sending ? 'Réservation…' : 'Confirmer la réservation'}
        </button>
      )}
    </form>
  )
}

function Reservation({ id }) {
  const { status, data, error } = useFetch(getEvent, id)

  if (status === 'loading') return <Loading />
  if (status === 'error')
    return <ErrorBanner>{getErrorMessage(error)}</ErrorBanner>
  return <ReservationForm initialEvent={data} />
}

function ReservationPage() {
  const { id } = useParams()

  return (
    <AppLayout>
      <div className="mx-auto max-w-xl">
        <Link
          to={`/evenements/${id}`}
          className="text-primary mb-4 inline-flex min-h-12 items-center font-bold"
        >
          ← Retour à l’événement
        </Link>
        <Reservation key={id} id={id} />
      </div>
    </AppLayout>
  )
}

export default ReservationPage
