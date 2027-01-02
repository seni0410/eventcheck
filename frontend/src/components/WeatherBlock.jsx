import { getWeather } from '../api/events'
import { useFetch } from '../hooks/useFetch'
import Icon from './Icon'

const SEVEN_DAYS = 7 * 24 * 60 * 60 * 1000

// Règle du projet : événement en extérieur, dans les 7 prochains jours
function needsWeather(event) {
  const delay = new Date(event.starts_at) - Date.now()
  return event.is_outdoor && delay >= 0 && delay <= SEVEN_DAYS
}

function Weather({ eventId }) {
  const { status, data } = useFetch(getWeather, eventId)

  if (status === 'loading') return <p role="status">Chargement de la météo…</p>
  // Une panne météo n'est pas une erreur pour l'utilisateur
  if (status === 'error' || !data.available) {
    return <p className="text-slate">Météo indisponible</p>
  }

  return (
    <>
      <p className="font-display text-2xl font-bold">
        {Math.round(data.temperature)} °C · {data.condition}
      </p>
      <p className="text-slate text-sm">Météo actuelle du lieu</p>
    </>
  )
}

function WeatherBlock({ event }) {
  if (!needsWeather(event)) return null

  return (
    <section
      aria-label="Météo"
      className="border-line bg-surface flex gap-3 rounded-2xl border p-4"
    >
      <span className="text-primary">
        <Icon name="sun" size={24} />
      </span>
      <div>
        <Weather eventId={event.id} />
      </div>
    </section>
  )
}

export default WeatherBlock
