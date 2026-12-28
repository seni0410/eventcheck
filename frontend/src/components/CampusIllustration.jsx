function CampusIllustration() {
  return (
    <aside className="relative hidden min-h-[560px] flex-col justify-between overflow-hidden rounded-2xl border border-line bg-mist p-8 lg:flex xl:p-12">
      <div className="relative z-1">
        <p className="inline-flex items-center gap-2 rounded-lg border border-line bg-surface px-3 py-2 text-sm font-bold text-primary">
          <span className="size-2 rounded-full bg-ticket" /> Vie étudiante
        </p>
        <h2 className="mt-6 max-w-sm text-[48px] tracking-tight">
          Vos événements,
          <br />
          un seul billet<span className="text-primary">.</span>
        </h2>
        <p className="mt-4 max-w-[300px] text-slate">
          Réservez votre place et présentez votre QR code à l’entrée.
        </p>
      </div>
      <svg
        aria-hidden="true"
        viewBox="0 0 460 282"
        className="mt-4 w-full overflow-visible"
        fill="none"
      >
        <defs>
          <pattern
            id="campus-grid"
            width="24"
            height="24"
            patternUnits="userSpaceOnUse"
          >
            <path d="M24 0H0V24" stroke="var(--color-line)" strokeWidth="1.5" />
          </pattern>
        </defs>
        <rect
          x="12"
          y="8"
          width="436"
          height="262"
          rx="16"
          fill="url(#campus-grid)"
        />
        <circle
          cx="230"
          cy="140"
          r="112"
          stroke="var(--color-field-border)"
          strokeDasharray="3 7"
        />
        <circle cx="230" cy="140" r="76" stroke="var(--color-line)" />
        <path
          d="M45 211h24m-12-12v24m322-166h30m-15-15v30"
          stroke="var(--color-primary)"
          strokeWidth="2"
          strokeLinecap="round"
        />
        <circle cx="73" cy="66" r="5" fill="var(--color-primary)" />
        <circle cx="396" cy="225" r="5" fill="var(--color-primary)" />
        <g transform="rotate(12 234 149)">
          <rect
            x="123"
            y="80"
            width="240"
            height="140"
            rx="16"
            fill="var(--color-surface)"
            stroke="var(--color-primary)"
            strokeWidth="2"
          />
          <path
            d="M178 197h127m-98 9h70"
            stroke="var(--color-line)"
            strokeWidth="3"
            strokeLinecap="round"
          />
        </g>
        <g transform="rotate(-12 222 139)">
          <rect
            x="98"
            y="65"
            width="248"
            height="142"
            rx="16"
            fill="var(--color-primary)"
          />
          <path
            d="M280 78v116"
            stroke="var(--color-surface)"
            strokeWidth="2"
            strokeDasharray="4 7"
          />
          <path
            d="M300 104h26m-26 10h26m-26 13h26m-26 8h26m-26 15h26m-26 8h26m-26 8h26"
            stroke="var(--color-surface)"
            strokeWidth="2"
          />
          <rect
            x="122"
            y="89"
            width="68"
            height="64"
            rx="12"
            fill="var(--color-ticket)"
          />
          <path
            d="m144 121 8 8 15-17"
            stroke="var(--color-ink)"
            strokeWidth="4"
            strokeLinecap="round"
            strokeLinejoin="round"
          />
          <path
            d="M124 174h118m-118 12h76"
            stroke="var(--color-surface)"
            strokeWidth="3"
            strokeLinecap="round"
          />
          <path
            d="M228 97c0 15-9 24-24 24 15 0 24 9 24 24 0-15 9-24 24-24-15 0-24-9-24-24Z"
            fill="var(--color-surface)"
          />
        </g>
      </svg>
      <div className="flex items-center gap-3 border-t border-line pt-4 text-sm font-bold text-slate">
        <span className="h-1 w-8 rounded-full bg-primary" /> Clubs scientifiques
        et associations
      </div>
    </aside>
  )
}

export default CampusIllustration
