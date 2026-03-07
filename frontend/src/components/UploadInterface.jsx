import { useCallback, useState, useRef } from 'react'
import { useDropzone } from 'react-dropzone'
import { motion, AnimatePresence } from 'framer-motion'
import { Upload, X, ScanLine, ChevronDown } from 'lucide-react'
import BodyMap from './BodyMap'
import { analyze } from '../api'

const LOCALIZATIONS = [
    'scalp', 'ear', 'face', 'neck', 'chest', 'abdomen',
    'back', 'trunk', 'upper extremity', 'lower extremity', 'hand', 'foot', 'genital',
]

export default function UploadInterface({ onResult }) {
    const [file, setFile] = useState(null)
    const [preview, setPreview] = useState(null)
    const [age, setAge] = useState('')
    const [sex, setSex] = useState('')
    const [localization, setLoc] = useState('')
    const [loading, setLoading] = useState(false)
    const [error, setError] = useState('')
    const [locMode, setLocMode] = useState('map') // 'map' | 'dropdown'
    const scanRef = useRef(null)

    const onDrop = useCallback((accepted) => {
        if (!accepted[0]) return
        setFile(accepted[0])
        setPreview(URL.createObjectURL(accepted[0]))
        setError('')
    }, [])

    const { getRootProps, getInputProps, isDragActive } = useDropzone({
        onDrop, accept: { 'image/*': ['.jpg', '.jpeg', '.png', '.webp', '.heic'] },
        maxSize: 10 * 1024 * 1024, multiple: false,
    })

    const removeFile = () => { setFile(null); setPreview(null) }

    const submit = async () => {
        if (!file) { setError('Please upload an image first'); return }
        setLoading(true); setError('')
        const fd = new FormData()
        fd.append('file', file)
        if (age) fd.append('age', age)
        if (sex) fd.append('sex', sex)
        if (localization) fd.append('localization', localization)
        try {
            const { data } = await analyze(fd)
            onResult(data)
        } catch (e) {
            setError(e.response?.data?.detail || 'Analysis failed. Please try again.')
        } finally { setLoading(false) }
    }

    return (
        <section id="analyze" className="section" style={{ background: 'var(--bg-deep)' }}>
            <div className="container">
                <div className="text-center mb-12">
                    <span className="pill mb-4 inline-flex">⚕ Diagnostic Interface</span>
                    <h2 className="font-display" style={{ fontSize: 'clamp(32px,4vw,52px)', color: 'var(--text-primary)', marginBottom: 12 }}>
                        Upload &amp; Analyze
                    </h2>
                    <p style={{ color: 'var(--text-secondary)', maxWidth: 520, margin: '0 auto', lineHeight: 1.6 }}>
                        Upload a clear dermoscopy or close-up photo of the lesion. Add optional metadata to improve accuracy.
                    </p>
                </div>

                <div className="glass rounded-3xl p-8 mx-auto" style={{ maxWidth: 740, border: '1px solid rgba(20,184,166,0.18)' }}>

                    {/* Upload Zone */}
                    {!preview ? (
                        <div {...getRootProps()} className="rounded-2xl cursor-pointer transition-all duration-200" style={{
                            border: `2px dashed ${isDragActive ? 'var(--accent-blue)' : 'rgba(59,130,246,0.3)'}`,
                            background: isDragActive ? 'rgba(59,130,246,0.08)' : 'rgba(59,130,246,0.04)',
                            padding: '52px 24px', textAlign: 'center',
                            boxShadow: isDragActive ? '0 0 0 4px rgba(59,130,246,0.1)' : 'none',
                        }}>
                            <input {...getInputProps()} aria-label="Upload skin lesion image" />
                            <div className="flex flex-col items-center gap-4">
                                {/* Custom scan icon */}
                                <div className="relative w-16 h-16 flex items-center justify-center rounded-2xl" style={{ background: 'rgba(59,130,246,0.1)', border: '1px solid rgba(59,130,246,0.25)' }}>
                                    <ScanLine size={28} style={{ color: 'var(--accent-cyan)' }} />
                                </div>
                                <div>
                                    <p style={{ color: 'var(--text-primary)', fontWeight: 500, marginBottom: 4 }}>
                                        {isDragActive ? 'Drop the image here…' : 'Drag & drop your image here'}
                                    </p>
                                    <p style={{ color: 'var(--text-muted)', fontSize: 14 }}>or <span style={{ color: 'var(--accent-cyan)', cursor: 'pointer' }}>click to browse</span></p>
                                </div>
                                <div className="flex gap-2 flex-wrap justify-center">
                                    {['JPG', 'PNG', 'HEIC', 'WebP'].map(f => (
                                        <span key={f} className="font-mono text-xs px-2 py-0.5 rounded" style={{ background: 'rgba(255,255,255,0.05)', color: 'var(--text-muted)', border: '1px solid var(--glass-border)' }}>{f}</span>
                                    ))}
                                    <span className="font-mono text-xs px-2 py-0.5 rounded" style={{ background: 'rgba(255,255,255,0.05)', color: 'var(--text-muted)', border: '1px solid var(--glass-border)' }}>Max 10MB</span>
                                </div>
                            </div>
                        </div>
                    ) : (
                        /* Image Preview with Scan Animation */
                        <div className="relative rounded-2xl overflow-hidden" style={{ height: 260, background: 'var(--bg-surface)' }}>
                            <img src={preview} alt="Uploaded lesion" className="w-full h-full" style={{ objectFit: 'contain' }} />
                            {!loading && (
                                <button onClick={removeFile} className="absolute top-3 right-3 w-8 h-8 rounded-full flex items-center justify-center" style={{ background: 'rgba(0,0,0,0.6)', color: '#fff', border: 'none', cursor: 'pointer' }}>
                                    <X size={14} />
                                </button>
                            )}
                            {loading && (
                                <div className="absolute inset-0" style={{ background: 'rgba(2,8,16,0.5)' }}>
                                    <div ref={scanRef} className="scan-line absolute left-0 right-0 h-0.5" style={{ background: 'linear-gradient(90deg, transparent, var(--accent-cyan), transparent)' }} />
                                    <div className="absolute inset-0 flex flex-col items-center justify-center gap-3">
                                        <div className="spin-slow w-10 h-10 rounded-full" style={{ border: '3px solid rgba(6,182,212,0.2)', borderTopColor: 'var(--accent-cyan)' }} />
                                        <p className="font-mono text-sm" style={{ color: 'var(--accent-cyan)' }}>Analyzing…</p>
                                    </div>
                                </div>
                            )}
                        </div>
                    )}

                    {/* Metadata Inputs */}
                    <div className="mt-6 grid grid-cols-1 sm:grid-cols-2 gap-4">
                        {/* Age */}
                        <div>
                            <label className="block text-sm mb-1.5" style={{ color: 'var(--text-secondary)' }}>Age <span style={{ color: 'var(--text-muted)' }}>(optional)</span></label>
                            <input type="number" min="1" max="120" placeholder="e.g. 42" className="glass-input font-mono"
                                value={age} onChange={e => setAge(e.target.value)} aria-label="Patient age" />
                        </div>

                        {/* Biological Sex — segmented control */}
                        <div>
                            <label className="block text-sm mb-1.5" style={{ color: 'var(--text-secondary)' }}>Biological Sex <span style={{ color: 'var(--text-muted)' }}>(optional)</span></label>
                            <div className="flex gap-2">
                                {['male', 'female'].map(s => (
                                    <button key={s} onClick={() => setSex(sex === s ? '' : s)}
                                        className="flex-1 py-2 rounded-lg text-sm capitalize transition-all"
                                        aria-pressed={sex === s}
                                        style={{
                                            border: '1px solid',
                                            borderColor: sex === s ? 'var(--accent-cyan)' : 'var(--glass-border)',
                                            background: sex === s ? 'rgba(6,182,212,0.12)' : 'rgba(11,26,46,0.8)',
                                            color: sex === s ? 'var(--accent-cyan)' : 'var(--text-secondary)',
                                            cursor: 'pointer',
                                        }}>{s}</button>
                                ))}
                            </div>
                        </div>
                    </div>

                    {/* Body Location */}
                    <div className="mt-4">
                        <div className="flex items-center justify-between mb-3">
                            <label className="text-sm" style={{ color: 'var(--text-secondary)' }}>Body Location <span style={{ color: 'var(--text-muted)' }}>(optional)</span></label>
                            <button onClick={() => setLocMode(locMode === 'map' ? 'dropdown' : 'map')}
                                className="flex items-center gap-1 text-xs px-3 py-1 rounded-lg transition-all"
                                style={{ background: 'rgba(59,130,246,0.08)', border: '1px solid var(--glass-border)', color: 'var(--accent-cyan)', cursor: 'pointer' }}>
                                {locMode === 'map' ? 'Use dropdown' : 'Use body map'} <ChevronDown size={12} />
                            </button>
                        </div>

                        {locMode === 'map' ? (
                            <div className="rounded-xl p-4" style={{ background: 'rgba(11,26,46,0.5)', border: '1px solid var(--glass-border)' }}>
                                <BodyMap value={localization} onChange={setLoc} />
                            </div>
                        ) : (
                            <select className="glass-input" value={localization} onChange={e => setLoc(e.target.value)} aria-label="Body location">
                                <option value="">Select location…</option>
                                {LOCALIZATIONS.map(l => <option key={l} value={l}>{l.charAt(0).toUpperCase() + l.slice(1)}</option>)}
                            </select>
                        )}
                    </div>

                    {/* Error */}
                    <AnimatePresence>
                        {error && (
                            <motion.div initial={{ opacity: 0, y: -6 }} animate={{ opacity: 1, y: 0 }} exit={{ opacity: 0 }}
                                className="mt-4 flex items-center gap-2 p-3 rounded-lg text-sm"
                                style={{ background: 'rgba(244,63,94,0.1)', border: '1px solid rgba(244,63,94,0.25)', color: 'var(--accent-rose)' }}>
                                ⚠ {error}
                            </motion.div>
                        )}
                    </AnimatePresence>

                    {/* Submit */}
                    <motion.button onClick={submit} disabled={loading || !file} whileTap={{ scale: 0.98 }}
                        className="btn-primary w-full justify-center mt-6"
                        style={{ fontSize: 15, padding: '14px', opacity: !file ? 0.5 : 1 }}>
                        {loading
                            ? <><span className="spin-slow inline-block w-4 h-4 border-2 border-white border-t-transparent rounded-full" /> Analyzing…</>
                            : <><ScanLine size={16} /> Run Analysis</>}
                    </motion.button>

                    {/* Disclaimer */}
                    <p className="text-center mt-4 text-xs" style={{ color: 'var(--text-muted)', lineHeight: 1.5 }}>
                        Results are AI-generated and should not replace professional medical advice. Always consult a licensed dermatologist.
                    </p>
                </div>
            </div>
        </section>
    )
}
