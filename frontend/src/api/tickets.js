import { api } from './client'

export async function getMyTickets() {
  const { data } = await api.get('/me/tickets')
  return data
}

export async function bookTicket(eventId, categoryId) {
  const { data } = await api.post(`/events/${eventId}/tickets`, {
    category_id: categoryId,
  })
  return data
}
