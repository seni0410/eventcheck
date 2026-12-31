import { BrowserRouter, Navigate, Route, Routes } from 'react-router-dom'
import EventDetailPage from './pages/EventDetailPage'
import EventsPage from './pages/EventsPage'
import LoginPage from './pages/LoginPage'
import NotFoundPage from './pages/NotFoundPage'
import RegisterPage from './pages/RegisterPage'
import ProtectedRoute from './components/ProtectedRoute'
import OrganizerEventsPage from './pages/OrganizerEventsPage'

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
        <Route element={<ProtectedRoute role="ORGANIZER" />}>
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
