import Icon from './Icon'

const RESULTS = {
  VALID: { color: 'bg-success', icon: 'check', title: 'Entrée validée' },
  ALREADY_USED: { color: 'bg-danger', icon: 'alert', title: 'Déjà scanné' },
  WRONG_EVENT: {
    color: 'bg-warning',
    icon: 'alert',
    title: 'Ce billet est pour un autre événement',
  },
  INVALID: { color: 'bg-danger', icon: 'alert', title: 'QR code invalide' },
}

function ScanResult({ result, time, onNext }) {
  const { color, icon, title } = RESULTS[result]

  return (
    <div
      className={`fixed inset-0 z-10 flex flex-col items-center justify-center gap-6 p-6 text-center text-white ${color}`}
    >
      <Icon name={icon} size={96} />
      <p role="alert" className="font-display text-[32px] font-bold">
        {title}
        {time && ` à ${time}`}
      </p>
      <button
        type="button"
        autoFocus
        onClick={onNext}
        className="text-ink min-h-14 w-full max-w-sm cursor-pointer rounded-lg bg-white text-lg font-bold"
      >
        Scanner le suivant
      </button>
    </div>
  )
}

export default ScanResult
