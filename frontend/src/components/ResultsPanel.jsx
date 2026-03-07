import { useState, useEffect, useRef } from 'react'
import { motion, AnimatePresence } from 'framer-motion'
import { Eye, RefreshCw, AlertTriangle, CheckCircle, ChevronDown, ChevronUp, ExternalLink } from 'lucide-react'

const CLASS_INFO = {
    mel: { name: 'Melanoma', short: 'Malignant melanocytic lesion', what: 'Melanoma is the most serious type of skin cancer. It develops in the cells that give skin its color. Early detection is critical — when found early it is almost always curable.' },
    bcc: { name: 'Basal Cell Carcinoma', short: 'Most common type of skin cancer', what: 'Basal cell carcinoma grows slowly and rarely spreads, but it can cause significant local damage if untreated. Highly curable with standard dermatological procedures.' },
    akiec: { name: 'Actinic Keratosis', short: 'Pre-malignant scaly skin patch', what: 'Actinic keratoses are rough, scaly patches caused by years of UV exposure. They are considered pre-cancerous and can develop into squamous cell carcinoma if untreated.' },
    bkl: { name: 'Benign Keratosis', short: 'Non-cancerous pigmented skin lesion', what: 'Benign keratoses (including seborrheic keratosis) are harmless growths that are very common with age. They do not require treatment unless for cosmetic reasons.' },
    df: { name: 'Dermatofibroma', short: 'Benign fibrous skin nodule', what: 'Dermatofibromas are common, harmless, firm bumps that appear on the skin. They are typically a response to a minor injury. No treatment necessary in most cases.' },
    nv: { name: 'Melanocytic Nevi', short: 'Common mole (benign)', what: 'Melanocytic nevi, or moles, are very common benign growths. Most are harmless; however, any changes in size, color, or shape should be evaluated.' },
    vasc: { name: 'Vascular Lesion', short: 'Benign blood vessel abnormality', what: 'Vascular lesions include cherry angiomas and other vessel abnormalities. They are generally benign and require no treatment, though cosmetic removal is possible.' },
}

const RISK_CONFIG = {
    LOW: { cls: 'low', icon: <CheckCircle size={16} />, label: 'Low Risk', action: 'Monitor at home with monthly self-checks. Re-evaluate in 12 months.', next: 'Monitor at Home', color: 'var(--accent-teal)' },
    MODERATE: { cls: 'mod', icon: <AlertTriangle size={16} />, label: 'Moderate Risk', action: 'Consult a dermatologist within 3 months for professional evaluation.', next: 'Book a Dermatologist', color: 'var(--accent-amber)' },
    HIGH: { cls: 'high', icon: <AlertTriangle size={16} />, label: 'High Risk', action: 'Seek evaluation within 1–2 weeks. Do not delay.', next: 'Seek Urgent Consultation', color: 'var(--accent-rose)' },
}

function ConfidenceRing({ value }) {
    const [animated, setAnimated] = useState(0)
    const r = 42, circ = 2 * Math.PI * r
    useEffect(() => {
        const t = setTimeout(() => setAnimated(value), 100)
        return () => clearTimeout(t)
    }, [value])

    return (
        <div className="relative flex items-center justify-center" style={{ width: 108, height: 108 }}>
            <svg width="108" height="108" viewBox="0 0 108 108" aria-label={`Confidence: ${Math.round(value * 100)}%`}>
                <circle cx="54" cy="54" r={r} fill="none" stroke="rgba(255,255,255,0.06)" strokeWidth="8" />
                <circle cx="54" cy="54" r={r} fill="none"
                    stroke="url(#cring)" strokeWidth="8" strokeLinecap="round"
                    strokeDasharray={circ}
                    strokeDashoffset={circ - animated * circ}
                    transform="rotate(-90 54 54)"
                    style={{ transition: 'stroke-dashoffset 1.2s cubic-bezier(0.16,1,0.3,1)' }} />
                <defs>
                    <linearGradient id="cring" x1="0%" y1="0%" x2="100%" y2="0%">
                        <stop offset="0%" stopColor="var(--accent-teal)" />
                        <stop offset="100%" stopColor="var(--accent-cyan)" />
                    </linearGradient>
                </defs>
            </svg>
            <div className="absolute flex flex-col items-center">
                <span className="font-mono font-medium" style={{ fontSize: 20, color: 'var(--text-primary)' }}>{Math.round(value * 100)}%</span>
                <span style={{ fontSize: 9, color: 'var(--text-muted)', letterSpacing: '0.05em' }}>CONFIDENCE</span>
            </div>
        </div>
    )
}

function RiskNeedle({ score }) {
    const [pos, setPos] = useState(0)
    useEffect(() => { const t = setTimeout(() => setPos(score), 100); return () => clearTimeout(t) }, [score])

    return (
        <div className="mt-3">
            <div className="relative h-3 rounded-full overflow-visible" style={{ background: 'linear-gradient(90deg, var(--accent-teal) 0%, var(--accent-amber) 50%, var(--accent-rose) 100%)' }}>
                <div className="absolute top-1/2 -translate-y-1/2 w-4 h-4 rounded-full border-2 border-white shadow-lg"
                    style={{ left: `calc(${pos * 100}% - 8px)`, background: 'white', transition: 'left 0.8s cubic-bezier(0.34,1.56,0.64,1)' }} />
            </div>
            <div className="flex justify-between mt-1.5 font-mono text-xs" style={{ color: 'var(--text-muted)' }}>
                <span>0.0</span><span>0.5</span><span>1.0</span>
            </div>
        </div>
    )
}

const CARD = { hidden: { opacity: 0, y: 40 }, show: { opacity: 1, y: 0, transition: { duration: 0.45, ease: [0.16, 1, 0.3, 1] } } }

export default function ResultsPanel({ result, onReset }) {
    const [showHeatmap, setShowHeatmap] = useState(true)
    const [expanded, setExpanded] = useState(false)
    const info = CLASS_INFO[result.predicted_class] || { name: result.predicted_class, short: '', what: '' }
    const risk = RISK_CONFIG[result.risk_level] || RISK_CONFIG.MODERATE
    const riskAccent = `card-accent-${risk.cls}`

    return (
        <section className="section" style={{ background: 'var(--bg-void)' }}>
            <div className="container">
                <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between mb-10 gap-4">
                    <div>
                        <span className="pill mb-2 inline-flex">✓ Analysis Complete</span>
                        <h2 className="font-display" style={{ fontSize: 'clamp(28px,3.5vw,44px)', color: 'var(--text-primary)' }}>Diagnostic Results</h2>
                    </div>
                    <button onClick={onReset} className="btn-ghost flex items-center gap-2 text-sm">
                        <RefreshCw size={14} /> New Analysis
                    </button>
                </div>

                <motion.div variants={{ show: { transition: { staggerChildren: 0.1 } } }} initial="hidden" animate="show"
                    className="grid grid-cols-1 lg:grid-cols-2 gap-5">

                    {/* ── Card A: Diagnosis ── */}
                    <motion.div variants={CARD} className={`glass rounded-2xl p-6 card-hover ${riskAccent}`}>
                        <div className="flex items-start justify-between mb-5">
                            <div>
                                <p className="font-mono text-xs uppercase tracking-widest mb-1" style={{ color: 'var(--text-muted)' }}>Diagnosis</p>
                                <h3 className="font-display text-3xl" style={{ color: 'var(--text-primary)' }}>{info.name}</h3>
                                <p className="text-sm mt-0.5" style={{ color: 'var(--text-secondary)' }}>{info.short}</p>
                            </div>
                            <span className={`risk-badge-${risk.cls} flex items-center gap-1.5 px-3 py-1.5 rounded-full text-xs font-semibold`} role="status">
                                {risk.icon} {risk.label}
                            </span>
                        </div>

                        <div className="flex items-center gap-6 mb-5">
                            <ConfidenceRing value={result.cnn_confidence} />
                            <div className="flex-1">
                                <p className="text-sm mb-3" style={{ color: 'var(--text-secondary)' }}>Model confidence in this classification</p>
                                <div className="flex items-center gap-2 text-xs font-mono" style={{ color: 'var(--text-muted)' }}>
                                    <span>Attention Score</span>
                                    <div className="flex-1 h-1 rounded-full" style={{ background: 'rgba(255,255,255,0.06)' }}>
                                        <div className="h-full rounded-full" style={{ width: `${Math.min(result.attention_score * 100, 100)}%`, background: 'var(--accent-blue)' }} />
                                    </div>
                                    <span style={{ color: 'var(--accent-cyan)' }}>{result.attention_score?.toFixed(3)}</span>
                                </div>
                            </div>
                        </div>

                        {/* Expandable info */}
                        <button onClick={() => setExpanded(!expanded)}
                            className="flex items-center gap-2 text-sm w-full text-left py-2 border-t"
                            style={{ color: 'var(--accent-cyan)', borderColor: 'var(--glass-border)', background: 'none', cursor: 'pointer' }}>
                            {expanded ? <ChevronUp size={14} /> : <ChevronDown size={14} />}
                            What is {info.name}?
                        </button>
                        <AnimatePresence>
                            {expanded && (
                                <motion.p initial={{ height: 0, opacity: 0 }} animate={{ height: 'auto', opacity: 1 }} exit={{ height: 0, opacity: 0 }}
                                    className="text-sm mt-3 leading-relaxed overflow-hidden" style={{ color: 'var(--text-secondary)' }}>
                                    {info.what}
                                </motion.p>
                            )}
                        </AnimatePresence>
                    </motion.div>

                    {/* ── Card B: GradCAM Heatmap ── */}
                    <motion.div variants={CARD} className="glass rounded-2xl p-6 card-hover">
                        <div className="flex items-center justify-between mb-4">
                            <p className="font-mono text-xs uppercase tracking-widest" style={{ color: 'var(--text-muted)' }}>GradCAM Explainability</p>
                            <button onClick={() => setShowHeatmap(!showHeatmap)}
                                className="flex items-center gap-2 text-xs px-3 py-1.5 rounded-lg transition-all"
                                style={{ background: showHeatmap ? 'rgba(59,130,246,0.15)' : 'rgba(255,255,255,0.05)', border: '1px solid var(--glass-border)', color: showHeatmap ? 'var(--accent-cyan)' : 'var(--text-muted)', cursor: 'pointer' }}
                                aria-pressed={showHeatmap}>
                                <Eye size={12} /> {showHeatmap ? 'Heatmap' : 'Original'}
                            </button>
                        </div>

                        <div className="relative rounded-xl overflow-hidden" style={{ height: 200 }}>
                            <AnimatePresence mode="wait">
                                <motion.img key={showHeatmap ? 'heat' : 'orig'}
                                    initial={{ opacity: 0 }} animate={{ opacity: 1 }} exit={{ opacity: 0 }} transition={{ duration: 0.4 }}
                                    src={`data:image/png;base64,${result.gradcam_image_b64}`}
                                    alt={showHeatmap ? 'GradCAM heatmap overlay' : 'Original scan'}
                                    className="w-full h-full" style={{ objectFit: 'contain' }}
                                    onError={e => e.target.style.display = 'none'} />
                            </AnimatePresence>
                        </div>
                        <p className="text-xs mt-3" style={{ color: 'var(--text-muted)', lineHeight: 1.5 }}>
                            🔴 Red regions indicate areas most influential in the AI's decision. This is not a medical heatmap — it shows model attention.
                        </p>
                    </motion.div>

                    {/* ── Card C: Risk Assessment ── */}
                    <motion.div variants={CARD} className={`glass rounded-2xl p-6 card-hover lg:col-span-2 ${riskAccent}`}>
                        <p className="font-mono text-xs uppercase tracking-widest mb-4" style={{ color: 'var(--text-muted)' }}>Risk Assessment</p>
                        <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
                            <div>
                                <div className="flex items-center justify-between mb-3">
                                    <div>
                                        <span className={`risk-badge-${risk.cls} flex items-center gap-1.5 px-3 py-1.5 rounded-full text-sm font-semibold w-fit mb-2`} role="status">
                                            {risk.icon} {risk.label}
                                        </span>
                                        <p className="font-mono text-3xl font-medium" style={{ color: risk.color }}>{result.risk_score?.toFixed(3)}</p>
                                    </div>
                                    <div className="text-right">
                                        <p className="text-xs font-mono" style={{ color: 'var(--text-muted)' }}>LESION COVERAGE</p>
                                        <p className="font-mono text-xl" style={{ color: 'var(--accent-cyan)' }}>{result.lesion_coverage_pct?.toFixed(1)}%</p>
                                        <p className="text-xs" style={{ color: 'var(--text-muted)' }}>of image area</p>
                                    </div>
                                </div>
                                <RiskNeedle score={result.risk_score} />
                            </div>
                            <div>
                                <p className="text-sm font-medium mb-3" style={{ color: 'var(--text-primary)' }}>What this means</p>
                                <ul className="space-y-2 mb-4">
                                    {[
                                        risk.action,
                                        'This score combines lesion morphology with your demographic metadata.',
                                        'Risk scores are probabilistic — not deterministic diagnoses.',
                                    ].map((t, i) => (
                                        <li key={i} className="flex gap-2 text-sm" style={{ color: 'var(--text-secondary)' }}>
                                            <span style={{ color: risk.color, marginTop: 2 }}>›</span> {t}
                                        </li>
                                    ))}
                                </ul>
                                <button className={`btn-primary w-full justify-center text-sm py-3`}
                                    style={{ background: risk.color === 'var(--accent-rose)' ? 'var(--accent-rose)' : risk.color === 'var(--accent-amber)' ? 'var(--accent-amber)' : 'var(--accent-teal)', boxShadow: `0 0 20px ${risk.color}40` }}>
                                    <ExternalLink size={14} /> {risk.next}
                                </button>
                            </div>
                        </div>
                    </motion.div>

                    {/* ── Card D: Segmentation ── */}
                    <motion.div variants={CARD} className="glass rounded-2xl p-6 card-hover lg:col-span-2">
                        <p className="font-mono text-xs uppercase tracking-widest mb-4" style={{ color: 'var(--text-muted)' }}>Lesion Segmentation</p>
                        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                            <div className="rounded-xl overflow-hidden" style={{ height: 180, background: 'var(--bg-surface)' }}>
                                <img src={`data:image/png;base64,${result.segmentation_mask_b64}`}
                                    alt="Segmentation mask" className="w-full h-full" style={{ objectFit: 'contain' }}
                                    onError={e => e.target.style.display = 'none'} />
                            </div>
                            <div className="flex flex-col justify-center gap-4">
                                <div className="grid grid-cols-2 gap-3">
                                    {[
                                        { label: 'Lesion Coverage', val: `${result.lesion_coverage_pct?.toFixed(1)}%` },
                                        { label: 'Attention Score', val: result.attention_score?.toFixed(3) },
                                        { label: 'Risk Score', val: result.risk_score?.toFixed(3) },
                                        { label: 'CNN Confidence', val: `${(result.cnn_confidence * 100).toFixed(1)}%` },
                                    ].map(({ label, val }) => (
                                        <div key={label} className="rounded-lg p-3" style={{ background: 'rgba(255,255,255,0.03)', border: '1px solid var(--glass-border)' }}>
                                            <p className="text-xs mb-1" style={{ color: 'var(--text-muted)' }}>{label}</p>
                                            <p className="font-mono font-medium" style={{ color: 'var(--accent-cyan)' }}>{val}</p>
                                        </div>
                                    ))}
                                </div>
                                <p className="text-xs" style={{ color: 'var(--text-muted)', lineHeight: 1.5 }}>
                                    Lesion boundary identified by adaptive thresholding + morphological refinement. These measurements assist clinical evaluation.
                                </p>
                            </div>
                        </div>
                    </motion.div>
                </motion.div>

                {/* Amber disclaimer strip */}
                <motion.div variants={CARD} initial="hidden" animate="show" className="mt-8 px-5 py-3 rounded-xl flex items-center gap-3 text-sm"
                    style={{ background: 'rgba(245,158,11,0.07)', border: '1px solid rgba(245,158,11,0.25)', color: 'var(--accent-amber)' }}>
                    ⚠ <span style={{ color: 'var(--text-secondary)' }}>This tool is for informational purposes only. It is not a substitute for a licensed dermatologist's evaluation. Always seek professional medical advice for any skin concern.</span>
                </motion.div>
            </div>
        </section>
    )
}
