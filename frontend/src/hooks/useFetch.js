import { useEffect, useState } from 'react'

// Lance la requête une fois. Pour réessayer, changer la prop key du composant.
export function useFetch(request, arg) {
  const [state, setState] = useState({ status: 'loading' })

  useEffect(() => {
    let active = true
    request(arg).then(
      (data) => active && setState({ status: 'ready', data }),
      (error) => active && setState({ status: 'error', error }),
    )
    return () => {
      active = false
    }
  }, [request, arg])

  return state
}
