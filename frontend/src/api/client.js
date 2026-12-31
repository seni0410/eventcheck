import axios from 'axios'
import { useAuthStore } from '../store/authStore'

export const api = axios.create({
  baseURL: import.meta.env.VITE_API_URL,
  timeout: 60000, // le serveur gratuit peut mettre du temps à se réveiller
})

api.interceptors.request.use((config) => {
  const { token } = useAuthStore.getState()
  if (token) config.headers.Authorization = `Bearer ${token}`
  return config
})

api.interceptors.response.use(
  (response) => response,
  (error) => {
    const code = error.response?.data?.code
    if (code === 'INVALID_TOKEN' || code === 'NOT_AUTHENTICATED') {
      useAuthStore.getState().expireSession()
    }
    return Promise.reject(error)
  },
)
