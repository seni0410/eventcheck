import { lazy, Suspense } from 'react'
import { BrowserRouter, Navigate, Route, Routes } from 'react-router-dom'
import Loading from './components/Loading'
import ProtectedRoute from './components/ProtectedRoute'
import EventDetailPage from './pages/EventDetailPage'
import EventsPage from './pages/EventsPage'
import LoginPage from './pages/LoginPage'
import NotFoundPage from './pages/NotFoundPage'
import OrganizerEventsPage from './pages/OrganizerEventsPage'
import MyTicketsPage from './pages/MyTicketsPage'
import RegisterPage from './pages/RegisterPage'
import ReservationPage from './pages/ReservationPage'
import TicketPage from './pages/TicketPage'

// Chargée à la demande : la bibliothèque caméra est lourde
const ScannerPage = lazy(() => import('./pages/ScannerPage'))

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<Navigate to="/evenements" replace />} />
        <Route path="/connexion" element={<LoginPage />} />
        <Route path="/inscription" element={<RegisterPage />} />
        <Route element={<ProtectedRoute />}>
          <Route path="/evenements" element={<EventsPage />} />
          <Route path="/evenements/:id" element={<EventDetailPage />} />
        </Route>
        <Route element={<ProtectedRoute role="PARTICIPANT" />}>
          <Route path="/mes-billets" element={<MyTicketsPage />} />
          <Route path="/mes-billets/:ticketId" element={<TicketPage />} />
          <Route
            path="/evenements/:id/reserver"
            element={<ReservationPage />}
          />
        </Route>
        <Route element={<ProtectedRoute role="ORGANIZER" />}>
          <Route
            path="/organisateur/evenements/:id/scanner"
            element={
              <Suspense fallback={<Loading />}>
                <ScannerPage />
              </Suspense>
            }
          />
          <Route
            path="/organisateur/evenements"
            element={<OrganizerEventsPage />}
          />
        </Route>
        <Route path="*" element={<NotFoundPage />} />
      </Routes>
    </BrowserRouter>
  )
}

export default App
