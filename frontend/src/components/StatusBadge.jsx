function StatusBadge({ status }) {
  const valid = status === 'VALID'
  return (
    <span
      className={`bg-mist inline-block rounded-lg px-3 py-1 text-sm font-bold ${valid ? 'text-success' : 'text-slate'}`}
    >
      {valid ? '✓ Valide' : 'Utilisé'}
    </span>
  )
}

export default StatusBadge
