import { api } from './client'

export async function getEvents() {
  const { data } = await api.get('/events')
  return data
}

export async function getEvent(id) {
  const { data } = await api.get(`/events/${id}`)
  return data
}

export async function getWeather(eventId) {
  const { data } = await api.get(`/events/${eventId}/weather`)
  return data
}
