import { getEvents } from './events'
import { getMyTickets } from './tickets'

// L'API ne renvoie que des identifiants : on ajoute l'événement et la catégorie
export async function getTicketsWithEvents() {
  const [tickets, events] = await Promise.all([getMyTickets(), getEvents()])
  return tickets.map((ticket) => {
    const event = events.find((e) => e.id === ticket.event_id)
    const category = event?.categories.find((c) => c.id === ticket.category_id)
    return { ...ticket, event, category }
  })
}
