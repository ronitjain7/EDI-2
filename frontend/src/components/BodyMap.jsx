// Interactive SVG body map — click a region to select localization
const REGIONS = [
    { id: 'scalp', label: 'Scalp/face', d: 'M95 10 C75 10 60 28 60 48 C60 65 75 75 95 78 C115 75 130 65 130 48 C130 28 115 10 95 10Z' },
    { id: 'neck', label: 'Neck', d: 'M80 78 L110 78 L108 100 L82 100Z' },
    { id: 'chest', label: 'Chest', d: 'M65 100 L125 100 L130 145 L60 145Z' },
    { id: 'abdomen', label: 'Abdomen', d: 'M62 145 L128 145 L125 185 L65 185Z' },
    { id: 'upper extremity', label: 'Upper extremity', d: 'M38 105 L60 105 L65 175 L42 170Z M125 105 L152 105 L148 170 L130 175Z' },
    { id: 'lower extremity', label: 'Lower extremity', d: 'M65 240 L92 240 L88 310 L60 310Z M98 240 L125 240 L130 310 L102 310Z' },
    { id: 'back', label: 'Back', d: 'M175 100 L235 100 L238 185 L172 185Z' },
    { id: 'trunk', label: 'Trunk', d: 'M172 185 L238 185 L235 240 L175 240Z' },
    { id: 'foot', label: 'Foot', d: 'M58 310 L90 310 L88 330 L50 328Z M100 310 L132 310 L140 328 L102 330Z' },
    { id: 'hand', label: 'Hand', d: 'M30 170 L44 170 L40 198 L28 196Z M148 170 L162 170 L162 196 L150 198Z' },
    { id: 'genital', label: 'Genital', d: 'M82 185 L108 185 L110 220 L80 220Z' },
    { id: 'ear', label: 'Ear', d: 'M60 50 C55 48 52 54 58 60 C64 66 68 60 62 55Z M128 50 C133 48 138 54 132 60 C126 66 122 60 128 55Z' },
]

export default function BodyMap({ value, onChange }) {
    return (
        <div className="flex flex-col items-center gap-3">
            <p className="text-sm mb-1" style={{ color: 'var(--text-secondary)' }}>
                Select the lesion location on the body
            </p>
            <div className="relative" style={{ width: 260, height: 340 }}>
                <svg viewBox="0 0 270 340" width="260" height="340" aria-label="Body map">
                    {/* Body silhouette background */}
                    <ellipse cx="95" cy="44" rx="38" ry="36" fill="rgba(11,26,46,0.8)" stroke="rgba(96,165,250,0.1)" strokeWidth="1" />
                    <rect x="62" y="78" width="66" height="162" rx="12" fill="rgba(11,26,46,0.8)" stroke="rgba(96,165,250,0.1)" strokeWidth="1" />
                    <rect x="28" y="100" width="36" height="100" rx="10" fill="rgba(11,26,46,0.8)" stroke="rgba(96,165,250,0.1)" strokeWidth="1" />
                    <rect x="126" y="100" width="36" height="100" rx="10" fill="rgba(11,26,46,0.8)" stroke="rgba(96,165,250,0.1)" strokeWidth="1" />
                    <rect x="64" y="238" width="32" height="92" rx="10" fill="rgba(11,26,46,0.8)" stroke="rgba(96,165,250,0.1)" strokeWidth="1" />
                    <rect x="98" y="238" width="32" height="92" rx="10" fill="rgba(11,26,46,0.8)" stroke="rgba(96,165,250,0.1)" strokeWidth="1" />
                    {/* Back body silhouette */}
                    <ellipse cx="200" cy="44" rx="35" ry="34" fill="rgba(11,26,46,0.8)" stroke="rgba(96,165,250,0.08)" strokeWidth="1" />
                    <rect x="170" y="78" width="62" height="165" rx="12" fill="rgba(11,26,46,0.8)" stroke="rgba(96,165,250,0.08)" strokeWidth="1" />

                    {/* Front label */}
                    <text x="95" y="325" textAnchor="middle" fontSize="9" fill="rgba(96,165,250,0.4)" fontFamily="var(--font-mono)">FRONT</text>
                    <text x="200" y="325" textAnchor="middle" fontSize="9" fill="rgba(96,165,250,0.4)" fontFamily="var(--font-mono)">BACK</text>

                    {/* Clickable regions */}
                    {REGIONS.map(r => {
                        const selected = value === r.id
                        return (
                            <path key={r.id} d={r.d}
                                fill={selected ? 'rgba(20,184,166,0.35)' : 'transparent'}
                                stroke={selected ? 'var(--accent-teal)' : 'rgba(96,165,250,0.15)'}
                                strokeWidth={selected ? 1.5 : 1}
                                style={{ cursor: 'pointer', transition: 'all 0.15s' }}
                                onClick={() => onChange(r.id)}
                                aria-label={r.label}
                                role="button"
                                tabIndex={0}
                                onKeyDown={e => e.key === 'Enter' && onChange(r.id)}
                                onMouseEnter={e => { if (!selected) e.target.setAttribute('fill', 'rgba(59,130,246,0.15)') }}
                                onMouseLeave={e => { if (!selected) e.target.setAttribute('fill', 'transparent') }}
                            />
                        )
                    })}
                </svg>
            </div>

            {/* Show selected */}
            {value ? (
                <div className="pill" style={{ fontSize: 11 }}>
                    📍 {REGIONS.find(r => r.id === value)?.label || value}
                </div>
            ) : (
                <p className="text-xs" style={{ color: 'var(--text-muted)' }}>No region selected</p>
            )}
        </div>
    )
}
