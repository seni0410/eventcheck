import Icon from './Icon'

function SubmitButton({ loading, children }) {
  return (
    <button
      type="submit"
      disabled={loading}
      className="bg-primary text-surface hover:bg-primary-hover disabled:bg-mist disabled:text-slate flex min-h-12 w-full cursor-pointer items-center justify-center gap-2 rounded-lg font-bold disabled:cursor-not-allowed"
    >
      {loading ? 'Patientez…' : children}
      {!loading && <Icon name="arrow" size={18} />}
    </button>
  )
}

export default SubmitButton
