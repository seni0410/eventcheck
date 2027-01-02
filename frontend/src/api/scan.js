import { api } from './client'

export async function scanTicket(eventId, token) {
  const { data } = await api.post('/scan', {
    event_id: Number(eventId),
    token,
  })
  return data
}
