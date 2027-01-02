import { Html5Qrcode } from 'html5-qrcode'
import { useEffect, useRef } from 'react'

// Lit un seul QR code avec la caméra (HTTPS ou localhost obligatoire)
function CameraReader({ onRead, onFail }) {
  const container = useRef(null)

  useEffect(() => {
    const box = document.createElement('div')
    box.id = `qr-${crypto.randomUUID()}`
    container.current.append(box)
    const reader = new Html5Qrcode(box.id)
    let done = false

    const started = reader
      .start(
        { facingMode: 'environment' },
        { fps: 10, qrbox: { width: 220, height: 220 } },
        (text) => {
          if (done) return
          done = true
          onRead(text)
        },
      )
      .then(
        () => true,
        () => {
          onFail()
          return false
        },
      )

    return () => {
      done = true
      started
        .then((ok) => ok && reader.stop())
        .catch(() => {})
        .finally(() => box.remove())
    }
  }, [onRead, onFail])

  return <div ref={container} className="overflow-hidden rounded-2xl" />
}

export default CameraReader
