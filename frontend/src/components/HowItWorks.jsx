import { useEffect, useRef } from 'react'
import { motion } from 'framer-motion'
import { Upload, Brain, Layers, Scissors, BarChart3 } from 'lucide-react'

const STEPS = [
    { icon: <Upload size={22} />, title: 'Upload Photo', desc: 'Drag & drop a clear photo of your skin lesion — any standard image format works.' },
    { icon: <Brain size={22} />, title: 'AI Classification', desc: 'ResNet50 CNN analyzes texture, color, and pattern across all 7 lesion categories.' },
    { icon: <Layers size={22} />, title: 'GradCAM Heatmap', desc: 'Gradient-weighted class activation maps show exactly which regions drove the decision.' },
    { icon: <Scissors size={22} />, title: 'Lesion Segmentation', desc: 'Adaptive thresholding isolates the lesion boundary and computes coverage metrics.' },
    { icon: <BarChart3 size={22} />, title: 'Risk Scoring', desc: 'A metadata risk model combines lesion type, age, sex, and body location into a final risk score.' },
]

export default function HowItWorks() {
    const refs = useRef([])

    useEffect(() => {
        const obs = new IntersectionObserver(
            (entries) => entries.forEach(e => { if (e.isIntersecting) e.target.classList.add('opacity-100', 'translate-y-0') }),
            { threshold: 0.2 }
        )
        refs.current.forEach(r => r && obs.observe(r))
        return () => obs.disconnect()
    }, [])

    return (
        <section id="how-it-works" className="section" style={{ background: 'var(--bg-deep)' }}>
            <div className="container">
                <div className="text-center mb-14">
                    <span className="pill mb-4 inline-flex">⚡ Pipeline</span>
                    <h2 className="font-display" style={{ fontSize: 'clamp(30px,4vw,50px)', color: 'var(--text-primary)', marginBottom: 12 }}>
                        How It Works
                    </h2>
                    <p style={{ color: 'var(--text-secondary)', maxWidth: 480, margin: '0 auto' }}>
                        Five precision steps — from raw image to actionable risk score.
                    </p>
                </div>

                {/* Desktop: horizontal timeline */}
                <div className="hidden lg:flex items-start gap-0 relative">
                    {/* Connecting line — draws on scroll */}
                    <div className="absolute top-10 left-0 right-0 h-px" style={{ background: 'linear-gradient(90deg, transparent, var(--accent-blue), transparent)', opacity: 0.2 }} />

                    {STEPS.map((step, i) => (
                        <div key={i} ref={el => refs.current[i] = el}
                            className="flex-1 opacity-0 translate-y-5 transition-all duration-500 px-4 text-center"
                            style={{ transitionDelay: `${i * 100}ms` }}>
                            {/* Number + icon */}
                            <div className="relative flex flex-col items-center mb-4">
                                <div className="w-20 h-20 rounded-2xl flex items-center justify-center glass card-hover"
                                    style={{ border: '1px solid rgba(59,130,246,0.2)', color: 'var(--accent-cyan)', position: 'relative', zIndex: 1 }}>
                                    {step.icon}
                                </div>
                                <span className="font-mono text-xs mt-2 px-2 py-0.5 rounded" style={{ background: 'rgba(59,130,246,0.1)', color: 'var(--accent-blue)', border: '1px solid rgba(59,130,246,0.2)' }}>
                                    0{i + 1}
                                </span>
                            </div>
                            <h3 className="font-ui font-semibold mb-2" style={{ color: 'var(--text-primary)', fontSize: 15 }}>{step.title}</h3>
                            <p style={{ color: 'var(--text-muted)', fontSize: 13, lineHeight: 1.6 }}>{step.desc}</p>
                        </div>
                    ))}
                </div>

                {/* Mobile: vertical */}
                <div className="flex lg:hidden flex-col gap-4">
                    {STEPS.map((step, i) => (
                        <motion.div key={i} initial={{ opacity: 0, x: -20 }} whileInView={{ opacity: 1, x: 0 }} viewport={{ once: true }} transition={{ delay: i * 0.08 }}
                            className="glass rounded-xl p-5 flex gap-4">
                            <div className="w-10 h-10 rounded-xl flex items-center justify-center flex-shrink-0" style={{ background: 'rgba(59,130,246,0.1)', color: 'var(--accent-cyan)', border: '1px solid rgba(59,130,246,0.2)' }}>
                                {step.icon}
                            </div>
                            <div>
                                <div className="flex items-center gap-2 mb-1">
                                    <span className="font-mono text-xs" style={{ color: 'var(--text-muted)' }}>0{i + 1}</span>
                                    <h3 className="font-semibold text-sm" style={{ color: 'var(--text-primary)' }}>{step.title}</h3>
                                </div>
                                <p className="text-sm" style={{ color: 'var(--text-muted)', lineHeight: 1.5 }}>{step.desc}</p>
                            </div>
                        </motion.div>
                    ))}
                </div>
            </div>
        </section>
    )
}
