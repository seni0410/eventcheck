import { Link } from 'react-router-dom'
import { useAuthStore } from '../store/authStore'
import Icon from './Icon'

function AppLayout({ children }) {
  const logout = useAuthStore((state) => state.logout)

  return (
    <div className="min-h-dvh">
      <header className="border-line bg-surface border-b">
        <div className="mx-auto flex min-h-16 max-w-[1264px] items-center justify-between px-4 sm:px-8">
          <Link
            to="/"
            className="font-display inline-flex min-h-12 items-center gap-2 text-2xl font-bold"
          >
            <span className="bg-primary text-surface grid size-8 place-items-center rounded-lg">
              <Icon name="ticket" size={23} />
            </span>
            <span>
              Event<span className="text-primary">Check</span>
            </span>
          </Link>
          <button
            type="button"
            onClick={logout}
            aria-label="Se déconnecter"
            className="text-slate hover:text-primary flex min-h-12 min-w-12 cursor-pointer items-center justify-center gap-2 font-bold"
          >
            <Icon name="logout" />
            <span className="hidden sm:inline">Se déconnecter</span>
          </button>
        </div>
      </header>
      <main className="mx-auto max-w-[1264px] px-4 py-6 sm:px-8">
        {children}
      </main>
    </div>
  )
}

export default AppLayout
