import { motion } from 'framer-motion'
import { Link } from 'react-router-dom'
import { Microscope, FlaskConical, ChevronRight, ShieldCheck, Zap } from 'lucide-react'

const FADE_UP = { hidden: { opacity: 0, y: 30 }, show: { opacity: 1, y: 0 } }

export default function Hero({ user }) {
    return (
        <section className="relative min-h-screen flex items-center overflow-hidden hex-bg" style={{ background: 'var(--bg-void)' }}>
            {/* Bioluminescent Orbs */}
            <div className="absolute inset-0 pointer-events-none">
                <div className="orb-1 absolute w-[600px] h-[600px] rounded-full" style={{ background: 'radial-gradient(circle, rgba(20,184,166,0.18) 0%, transparent 70%)', top: '-10%', left: '-15%' }} />
                <div className="orb-2 absolute w-[500px] h-[500px] rounded-full" style={{ background: 'radial-gradient(circle, rgba(59,130,246,0.15) 0%, transparent 70%)', bottom: '-5%', right: '-10%' }} />
                <div className="orb-3 absolute w-[400px] h-[400px] rounded-full" style={{ background: 'radial-gradient(circle, rgba(99,102,241,0.12) 0%, transparent 70%)', top: '50%', right: '30%' }} />
            </div>

            <div className="container relative z-10 grid grid-cols-1 lg:grid-cols-2 gap-12 lg:gap-16 items-center py-24 lg:py-32">
                {/* Left — Copy */}
                <motion.div variants={{ show: { transition: { staggerChildren: 0.08 } } }} initial="hidden" animate="show">
                    {/* Badge */}
                    <motion.div variants={FADE_UP} className="mb-6">
                        <span className="pill">
                            <span style={{ width: 6, height: 6, borderRadius: '50%', background: 'var(--accent-teal)', display: 'inline-block', animation: 'badge-pulse 2s ease-in-out infinite' }} />
                            🔬 AI-Powered · ResNet50 · GradCAM Explainability
                        </span>
                    </motion.div>

                    {/* Headline */}
                    <motion.h1 variants={FADE_UP} className="font-display" style={{ fontSize: 'clamp(44px, 6vw, 72px)', lineHeight: 1.05, color: 'var(--text-primary)', marginBottom: '20px', letterSpacing: '-0.02em' }}>
                        Understand<br />
                        <span style={{ background: 'linear-gradient(135deg, var(--accent-teal), var(--accent-blue))', WebkitBackgroundClip: 'text', WebkitTextFillColor: 'transparent' }}>
                            your skin.
                        </span><br />
                        In seconds.
                    </motion.h1>

                    {/* Subtext */}
                    <motion.p variants={FADE_UP} style={{ fontSize: 18, color: 'var(--text-secondary)', lineHeight: 1.65, marginBottom: '36px', maxWidth: 480 }}>
                        Trained on 10,000+ clinical dermoscopy images with 89% validation accuracy.<br />
                        Every prediction explained — not just a score, but the reason behind it.
                    </motion.p>

                    {/* CTAs */}
                    <motion.div variants={FADE_UP} className="flex flex-wrap gap-3">
                        <Link to={user ? '/analyze' : '/signup'} className="btn-primary" style={{ fontSize: 16, padding: '15px 32px' }}>
                            <Microscope size={18} /> Analyze My Skin
                        </Link>
                        <a href="#how-it-works" className="btn-ghost" style={{ fontSize: 16, padding: '14px 32px' }}>
                            See How It Works <ChevronRight size={16} />
                        </a>
                    </motion.div>

                    {/* Trust signals */}
                    <motion.div variants={FADE_UP} className="flex flex-wrap gap-5 mt-10">
                        {[
                            { icon: <ShieldCheck size={15} />, label: '89% Accuracy' },
                            { icon: <FlaskConical size={15} />, label: '7 Lesion Classes' },
                            { icon: <Zap size={15} />, label: 'Results in < 3s' },
                        ].map(({ icon, label }) => (
                            <div key={label} className="flex items-center gap-2 text-sm" style={{ color: 'var(--text-muted)' }}>
                                <span style={{ color: 'var(--accent-cyan)' }}>{icon}</span> {label}
                            </div>
                        ))}
                    </motion.div>
                </motion.div>

                {/* Right — Floating Mockup Card */}
                <motion.div initial={{ opacity: 0, x: 40 }} animate={{ opacity: 1, x: 0 }} transition={{ delay: 0.3, duration: 0.6 }}
                    className="hidden lg:flex justify-center">
                    <div className="float-card glass rounded-3xl p-6 w-full max-w-sm" style={{ border: '1px solid rgba(20,184,166,0.25)' }}>
                        {/* Mock scan */}
                        <div className="rounded-xl overflow-hidden relative mb-4" style={{ height: 200, background: 'var(--bg-surface)' }}>
                            {/* Mock GradCAM heatmap overlay */}
                            <div className="absolute inset-0 flex items-center justify-center">
                                <div style={{ width: 120, height: 120, borderRadius: '50%', background: 'radial-gradient(circle, rgba(244,63,94,0.6) 0%, rgba(245,158,11,0.4) 40%, rgba(20,184,166,0.2) 70%, transparent 90%)' }} />
                            </div>
                            <div className="absolute inset-0 flex items-center justify-center">
                                <div style={{ width: 80, height: 80, borderRadius: '50%', background: 'rgba(244,63,94,0.3)', boxShadow: '0 0 30px rgba(244,63,94,0.5)' }} />
                            </div>
                            {/* Scan label */}
                            <div className="absolute top-3 left-3">
                                <span className="pill" style={{ fontSize: 10, padding: '3px 8px' }}>GradCAM Active</span>
                            </div>
                            {/* Region highlighter */}
                            <div className="absolute bottom-3 right-3 px-2 py-1 rounded" style={{ background: 'rgba(244,63,94,0.15)', border: '1px solid rgba(244,63,94,0.3)', fontSize: 11, color: 'var(--accent-rose)', fontFamily: 'var(--font-mono)' }}>
                                High Attention Region
                            </div>
                        </div>

                        {/* Diagnosis */}
                        <div className="mb-4">
                            <div className="flex items-center justify-between mb-2">
                                <span className="text-xs uppercase tracking-widest" style={{ color: 'var(--text-muted)', fontFamily: 'var(--font-mono)' }}>Diagnosis</span>
                                <span className="risk-badge-high px-2 py-0.5 rounded-full text-xs font-mono">HIGH RISK</span>
                            </div>
                            <p className="font-display text-2xl" style={{ color: 'var(--text-primary)' }}>Melanoma</p>
                            <p className="text-xs mt-0.5" style={{ color: 'var(--text-secondary)' }}>Malignant melanocytic lesion</p>
                        </div>

                        {/* Confidence bar */}
                        <div className="mb-4">
                            <div className="flex justify-between text-xs mb-1.5" style={{ color: 'var(--text-muted)' }}>
                                <span>CNN Confidence</span>
                                <span className="font-mono" style={{ color: 'var(--accent-cyan)' }}>87.4%</span>
                            </div>
                            <div className="rounded-full h-1.5" style={{ background: 'rgba(255,255,255,0.06)' }}>
                                <div className="h-full rounded-full" style={{ width: '87.4%', background: 'linear-gradient(90deg, var(--accent-teal), var(--accent-cyan))' }} />
                            </div>
                        </div>

                        {/* Risk meter mini */}
                        <div className="rounded-xl p-3" style={{ background: 'rgba(244,63,94,0.08)', border: '1px solid rgba(244,63,94,0.2)' }}>
                            <div className="flex items-center justify-between">
                                <span className="text-xs" style={{ color: 'var(--text-muted)' }}>Risk Score</span>
                                <span className="font-mono text-sm" style={{ color: 'var(--accent-rose)' }}>0.82</span>
                            </div>
                            <div className="h-1.5 rounded-full mt-2" style={{ background: 'linear-gradient(90deg, var(--accent-teal) 0%, var(--accent-amber) 50%, var(--accent-rose) 100%)' }} />
                            <div className="flex justify-between text-xs mt-1" style={{ color: 'var(--text-muted)' }}>
                                <span>Low</span><span>Mod</span><span>High</span>
                            </div>
                        </div>
                    </div>
                </motion.div>
            </div>
        </section>
    )
}
