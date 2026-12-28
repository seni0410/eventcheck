import { useAuthStore } from '../store/authStore'

function LogoutButton() {
  const logout = useAuthStore((state) => state.logout)

  return (
    <button
      type="button"
      onClick={logout}
      className="text-primary h-12 px-4 underline"
    >
      Se déconnecter
    </button>
  )
}

export default LogoutButton
