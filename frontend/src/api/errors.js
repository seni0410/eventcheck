export function getErrorMessage(error) {
  if (!error.response) return 'Serveur injoignable. Réessayez dans un instant.'
  const { detail } = error.response.data ?? {}
  return typeof detail === 'string' ? detail : 'Vérifiez les champs saisis.'
}
