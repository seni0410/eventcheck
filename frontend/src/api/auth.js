import { api } from './client'

export async function login(email, password) {
  const { data } = await api.post('/auth/login', { email, password })
  const me = await api.get('/auth/me', {
    headers: { Authorization: `Bearer ${data.access_token}` },
  })
  return { token: data.access_token, user: me.data }
}

export async function register(email, password, role) {
  await api.post('/auth/register', { email, password, role })
}
