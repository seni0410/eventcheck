import { useState } from 'react'
import { Link, Navigate } from 'react-router-dom'
import { login } from '../api/auth'
import { getErrorMessage } from '../api/errors'
import AuthLayout from '../components/AuthLayout'
import ErrorBanner from '../components/ErrorBanner'
import SubmitButton from '../components/SubmitButton'
import TextField from '../components/TextField'
import { homeFor, useAuthStore } from '../store/authStore'

function LoginPage() {
  const { user, expired, setSession } = useAuthStore()
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const [error, setError] = useState('')
  const [loading, setLoading] = useState(false)

  if (user) return <Navigate to={homeFor(user)} replace />

  async function handleSubmit(event) {
    event.preventDefault()
    setError('')
    setLoading(true)
    try {
      setSession(await login(email, password))
    } catch (err) {
      setError(getErrorMessage(err))
      setLoading(false)
    }
  }
  const message =
    error || (expired && 'Votre session a expiré. Reconnectez-vous.')

  return (
    <AuthLayout
      title="Connexion"
      description="Connectez-vous pour retrouver les événements du campus."
    >
      {message && <ErrorBanner>{message}</ErrorBanner>}
      <form onSubmit={handleSubmit} className="space-y-4">
        <TextField
          label="E-mail"
          type="email"
          autoComplete="email"
          placeholder="vous@exemple.fr"
          value={email}
          onChange={(e) => setEmail(e.target.value)}
        />
        <TextField
          label="Mot de passe"
          type="password"
          autoComplete="current-password"
          placeholder="Votre mot de passe"
          value={password}
          onChange={(e) => setPassword(e.target.value)}
        />
        <SubmitButton loading={loading}>Se connecter</SubmitButton>
      </form>
      <p className="text-slate mt-4 text-sm">
        Pas encore de compte ?{' '}
        <Link
          to="/inscription"
          className="text-primary inline-block py-3 font-bold"
        >
          Créer un compte
        </Link>
      </p>
    </AuthLayout>
  )
}

export default LoginPage
