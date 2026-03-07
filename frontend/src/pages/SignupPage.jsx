import { useState } from 'react'
import { Link, useNavigate } from 'react-router-dom'
import { motion } from 'framer-motion'
import { Eye, EyeOff, Microscope, ArrowRight, AlertCircle } from 'lucide-react'
import { signup, login } from '../api'

export default function SignupPage({ onLogin }) {
    const nav = useNavigate()
    const [form, setForm] = useState({ name: '', email: '', password: '', confirm: '' })
    const [error, setError] = useState('')
    const [loading, setLoading] = useState(false)
    const [show, setShow] = useState(false)

    const submit = async (e) => {
        e.preventDefault()
        setError('')
        if (form.password !== form.confirm) { setError('Passwords do not match'); return }
        if (form.password.length < 8) { setError('Password must be at least 8 characters'); return }
        setLoading(true)
        try {
            await signup({ name: form.name, email: form.email, password: form.password })
            const { data } = await login({ email: form.email, password: form.password })
            onLogin(data.access_token, { email: form.email })
            nav('/analyze')
        } catch (err) {
            setError(err.response?.data?.detail || 'Registration failed. Try again.')
        } finally { setLoading(false) }
    }

    return (
        <div className="min-h-screen hex-bg" style={{ background: 'var(--bg-void)' }}>
            <div className="fixed inset-0 pointer-events-none overflow-hidden">
                <div className="orb-1 absolute w-96 h-96 rounded-full opacity-10" style={{ background: 'radial-gradient(circle, var(--accent-teal), transparent 70%)', top: '15%', right: '10%' }} />
                <div className="orb-3 absolute w-72 h-72 rounded-full opacity-8" style={{ background: 'radial-gradient(circle, #6366f1, transparent 70%)', bottom: '25%', left: '10%' }} />
            </div>

            <div className="min-h-screen flex flex-col items-center justify-center p-6">
                <motion.div initial={{ opacity: 0, y: -20 }} animate={{ opacity: 1, y: 0 }} className="mb-8 flex items-center gap-2">
                    <Microscope size={28} style={{ color: 'var(--accent-cyan)' }} />
                    <span className="font-display text-2xl" style={{ color: 'var(--text-primary)' }}>DermAI</span>
                </motion.div>

                <motion.div initial={{ opacity: 0, y: 24 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: 0.1 }}
                    className="glass rounded-2xl p-8 w-full max-w-md">
                    <h1 className="font-display text-3xl mb-1" style={{ color: 'var(--text-primary)' }}>Create account</h1>
                    <p className="mb-8" style={{ color: 'var(--text-secondary)', fontSize: 14 }}>Start your free skin health monitoring journey</p>

                    {error && (
                        <div className="flex items-center gap-2 mb-5 p-3 rounded-lg text-sm" style={{ background: 'rgba(244,63,94,0.1)', border: '1px solid rgba(244,63,94,0.25)', color: 'var(--accent-rose)' }}>
                            <AlertCircle size={16} /> {error}
                        </div>
                    )}

                    <form onSubmit={submit} className="flex flex-col gap-4">
                        <div>
                            <label className="block mb-1.5 text-sm" style={{ color: 'var(--text-secondary)' }}>Full Name</label>
                            <input type="text" required minLength={2} placeholder="Jane Smith" className="glass-input"
                                value={form.name} onChange={e => setForm({ ...form, name: e.target.value })} />
                        </div>
                        <div>
                            <label className="block mb-1.5 text-sm" style={{ color: 'var(--text-secondary)' }}>Email address</label>
                            <input type="email" required placeholder="you@example.com" className="glass-input"
                                value={form.email} onChange={e => setForm({ ...form, email: e.target.value })} />
                        </div>
                        <div>
                            <label className="block mb-1.5 text-sm" style={{ color: 'var(--text-secondary)' }}>Password</label>
                            <div className="relative">
                                <input type={show ? 'text' : 'password'} required placeholder="Min. 8 characters" className="glass-input pr-10"
                                    value={form.password} onChange={e => setForm({ ...form, password: e.target.value })} />
                                <button type="button" onClick={() => setShow(!show)} className="absolute right-3 top-1/2 -translate-y-1/2 opacity-50 hover:opacity-100" style={{ color: 'var(--text-secondary)', background: 'none', border: 'none', cursor: 'pointer' }}>
                                    {show ? <EyeOff size={16} /> : <Eye size={16} />}
                                </button>
                            </div>
                        </div>
                        <div>
                            <label className="block mb-1.5 text-sm" style={{ color: 'var(--text-secondary)' }}>Confirm password</label>
                            <input type={show ? 'text' : 'password'} required placeholder="••••••••" className="glass-input"
                                value={form.confirm} onChange={e => setForm({ ...form, confirm: e.target.value })} />
                        </div>
                        <button type="submit" className="btn-primary justify-center mt-2" disabled={loading}>
                            {loading ? <span className="spin-slow inline-block w-4 h-4 border-2 border-white border-t-transparent rounded-full" /> : <><ArrowRight size={16} /> Create Account</>}
                        </button>
                    </form>

                    <p className="mt-6 text-center text-sm" style={{ color: 'var(--text-muted)' }}>
                        Already have an account?{' '}
                        <Link to="/login" style={{ color: 'var(--accent-cyan)' }} className="hover:underline">Sign in</Link>
                    </p>
                </motion.div>
            </div>
        </div>
    )
}
