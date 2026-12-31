import { useId, useState } from 'react'
import Icon from './Icon'

function TextField({ label, type = 'text', ...props }) {
  const id = useId()
  const [visible, setVisible] = useState(false)
  const isPassword = type === 'password'

  return (
    <div className="space-y-2">
      <label htmlFor={id} className="block font-bold">
        {label}
      </label>
      <div className="relative">
        <input
          {...props}
          id={id}
          required
          type={isPassword && visible ? 'text' : type}
          className={`border-field-border bg-surface placeholder:text-slate min-h-12 w-full rounded-lg border px-4 ${isPassword ? 'pr-14' : ''}`}
        />
        {isPassword && (
          <button
            type="button"
            aria-label="Afficher le mot de passe"
            aria-pressed={visible}
            onClick={() => setVisible(!visible)}
            className="text-slate hover:text-primary absolute inset-y-0 right-0 grid w-12 cursor-pointer place-items-center"
          >
            <Icon name={visible ? 'eyeOff' : 'eye'} />
          </button>
        )}
      </div>
    </div>
  )
}

export default TextField
