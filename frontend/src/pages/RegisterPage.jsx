import { useState } from 'react'
import { Link, Navigate } from 'react-router-dom'
import { login, register } from '../api/auth'
import { getErrorMessage } from '../api/errors'
import AuthLayout from '../components/AuthLayout'
import ErrorBanner from '../components/ErrorBanner'
import Icon from '../components/Icon'
import SubmitButton from '../components/SubmitButton'
import TextField from '../components/TextField'
import { homeFor, useAuthStore } from '../store/authStore'

const roles = [
  {
    value: 'PARTICIPANT',
    title: 'Je participe',
    text: 'Découvrir les événements',
    icon: 'ticket',
  },
  {
    value: 'ORGANIZER',
    title: 'J’organise',
    text: 'Gérer mes événements',
    icon: 'calendar',
  },
]

function RegisterPage() {
  const { user, setSession } = useAuthStore()
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const [role, setRole] = useState('PARTICIPANT')
  const [error, setError] = useState('')
  const [loading, setLoading] = useState(false)

  if (user) return <Navigate to={homeFor(user)} replace />

  async function handleSubmit(event) {
    event.preventDefault()
    setError('')
    setLoading(true)
    try {
      await register(email, password, role)
      setSession(await login(email, password))
    } catch (err) {
      setError(getErrorMessage(err))
      setLoading(false)
    }
  }

  return (
    <AuthLayout
      title="Inscription"
      description="Créez votre compte pour rejoindre la vie du campus."
    >
      {error && <ErrorBanner>{error}</ErrorBanner>}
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
          autoComplete="new-password"
          minLength={8}
          maxLength={64}
          placeholder="Au moins 8 caractères"
          value={password}
          onChange={(e) => setPassword(e.target.value)}
        />
        <fieldset>
          <legend className="mb-2 font-bold">
            Comment utiliserez-vous EventCheck ?
          </legend>
          <div className="grid grid-cols-2 gap-3">
            {roles.map((option) => (
              <label
                key={option.value}
                className={`has-focus-visible:outline-primary relative flex cursor-pointer flex-col gap-1 rounded-2xl border p-3 has-focus-visible:outline-3 ${role === option.value ? 'border-primary bg-mist' : 'border-field-border bg-surface'}`}
              >
                <input
                  type="radio"
                  name="role"
                  value={option.value}
                  checked={role === option.value}
                  onChange={() => setRole(option.value)}
                  className="sr-only"
                />
                <span className="text-primary">
                  <Icon name={option.icon} />
                </span>
                {role === option.value && (
                  <span className="text-primary absolute top-3 right-3">
                    <Icon name="check" size={16} />
                  </span>
                )}
                <span className="font-bold">{option.title}</span>
                <span className="text-slate text-sm">{option.text}</span>
              </label>
            ))}
          </div>
        </fieldset>
        <SubmitButton loading={loading}>Créer mon compte</SubmitButton>
      </form>
      <p className="text-slate mt-4 text-sm">
        Déjà un compte ?{' '}
        <Link
          to="/connexion"
          className="text-primary inline-block py-3 font-bold"
        >
          Se connecter
        </Link>
      </p>
    </AuthLayout>
  )
}

export default RegisterPage
