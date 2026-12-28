import Icon from './Icon'

function ErrorBanner({ children }) {
  return (
    <div
      role="alert"
      className="border-danger text-danger mb-4 flex gap-3 rounded-lg border px-4 py-3 font-bold"
    >
      <Icon name="alert" />
      <p>{children}</p>
    </div>
  )
}

export default ErrorBanner
