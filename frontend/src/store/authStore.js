import { create } from 'zustand'
import { createJSONStorage, persist } from 'zustand/middleware'

// sessionStorage : la session reste après un rechargement, pas après fermeture de l'onglet
export const useAuthStore = create(
  persist(
    (set) => ({
      token: null,
      user: null,
      expired: false,
      setSession: ({ token, user }) => set({ token, user, expired: false }),
      logout: () => set({ token: null, user: null, expired: false }),
      expireSession: () => set({ token: null, user: null, expired: true }),
    }),
    {
      name: 'eventcheck-auth',
      storage: createJSONStorage(() => sessionStorage),
    },
  ),
)

export function homeFor(user) {
  return user?.role === 'ORGANIZER' ? '/organisateur/evenements' : '/evenements'
}
