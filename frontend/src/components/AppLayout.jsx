import { Link, NavLink } from 'react-router-dom'
import { homeFor, useAuthStore } from '../store/authStore'
import Icon from './Icon'

function tabClass({ isActive }) {
  const color = isActive
    ? 'border-primary text-primary'
    : 'border-transparent text-slate'
  return `flex min-h-12 items-center border-b-2 px-3 font-bold ${color}`
}

function AppLayout({ children }) {
  const logout = useAuthStore((state) => state.logout)
  const role = useAuthStore((state) => state.user?.role)
  const home = useAuthStore((state) => homeFor(state.user))

  return (
    <div className="min-h-dvh">
      <header className="border-line bg-surface border-b">
        <div className="mx-auto flex min-h-16 max-w-[1264px] items-center justify-between px-4 sm:px-8">
          <Link
            to={home}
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
      {role === 'PARTICIPANT' && (
        <nav
          aria-label="Navigation principale"
          className="border-line bg-surface border-b"
        >
          <div className="mx-auto flex max-w-[1264px] gap-2 px-4 sm:px-8">
            <NavLink to="/evenements" className={tabClass}>
              Événements
            </NavLink>
            <NavLink to="/mes-billets" className={tabClass}>
              Mes billets
            </NavLink>
          </div>
        </nav>
      )}
      <main className="mx-auto max-w-[1264px] px-4 py-6 sm:px-8">
        {children}
      </main>
    </div>
  )
}

export default AppLayout
