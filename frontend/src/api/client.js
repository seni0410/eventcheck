import axios from 'axios'

// Un seul client pour toute l'application. L'adresse vient du fichier .env
export const api = axios.create({
  baseURL: import.meta.env.VITE_API_URL,
  timeout: 60000, // le serveur gratuit peut mettre du temps à se réveiller
})
