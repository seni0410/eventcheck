import { Navigate, Outlet } from 'react-router-dom'
import { homeFor, useAuthStore } from '../store/authStore'

function ProtectedRoute({ role }) {
  const user = useAuthStore((state) => state.user)

  if (!user) return <Navigate to="/connexion" replace />
  if (role && user.role !== role) return <Navigate to={homeFor(user)} replace />
  return <Outlet />
}

export default ProtectedRoute
