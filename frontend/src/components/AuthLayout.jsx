import { Link } from 'react-router-dom'
import CampusIllustration from './CampusIllustration'
import Icon from './Icon'

function AuthLayout({ title, description, children }) {
  return (
    <div className="flex min-h-dvh flex-col">
      <header className="border-line bg-surface border-b">
        <div className="mx-auto flex min-h-16 max-w-[1264px] items-center px-4 sm:px-8">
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
        </div>
      </header>
      <main className="mx-auto grid w-full max-w-[1264px] flex-1 items-center gap-8 px-4 py-8 sm:px-8 lg:grid-cols-2 lg:gap-16">
        <section className="mx-auto w-full max-w-[480px]">
          <div className="border-line bg-surface rounded-2xl border p-6 sm:p-8">
            <p className="bg-mist text-primary mb-3 inline-flex items-center gap-2 rounded-lg px-3 py-2 text-sm font-bold">
              <Icon name="user" size={16} /> Espace étudiant
            </p>
            <h1>{title}</h1>
            <p className="text-slate mt-2 mb-6">{description}</p>
            {children}
          </div>
        </section>
        <CampusIllustration />
      </main>
      <footer className="border-line text-slate border-t">
        <div className="mx-auto flex max-w-[1264px] flex-wrap justify-between gap-2 px-4 py-4 text-sm sm:px-8">
          <span className="font-bold">EventCheck</span>
          <span>La billetterie des clubs étudiants</span>
        </div>
      </footer>
    </div>
  )
}

export default AuthLayout
