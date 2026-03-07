import { motion } from 'framer-motion'
import { ShieldCheck, Eye, AlertTriangle } from 'lucide-react'

const CARDS = [
    { icon: <ShieldCheck size={20} />, title: 'Trained on 10,000+ Images', desc: 'HAM10000 dataset — a validated, gold-standard dermoscopy image collection used widely in clinical AI research.' },
    { icon: <Eye size={20} />, title: 'GradCAM Explainability', desc: 'Every prediction includes a visual heatmap so you see exactly what the model is responding to — no black box.' },
    { icon: <AlertTriangle size={20} />, title: 'Not a Replacement', desc: 'This tool is a screening aid, not a diagnosis. Results should always be discussed with a qualified dermatologist.' },
]

export default function TrustSection() {
    return (
        <section className="section" style={{ background: 'var(--bg-void)' }}>
            <div className="container">
                <div className="text-center mb-12">
                    <span className="pill mb-4 inline-flex">📊 Validated Performance</span>
                    <h2 className="font-display" style={{ fontSize: 'clamp(30px,4vw,50px)', color: 'var(--text-primary)', marginBottom: 12 }}>
                        Built on Evidence
                    </h2>
                </div>

                {/* Big accuracy stat */}
                <motion.div initial={{ opacity: 0, scale: 0.96 }} whileInView={{ opacity: 1, scale: 1 }} viewport={{ once: true }}
                    className="text-center mb-14">
                    <div className="font-mono inline-block" style={{ fontSize: 'clamp(56px, 10vw, 100px)', fontWeight: 500, background: 'linear-gradient(135deg, var(--accent-teal), var(--accent-blue))', WebkitBackgroundClip: 'text', WebkitTextFillColor: 'transparent', lineHeight: 1 }}>
                        89.0<span style={{ fontSize: '0.5em' }}>%</span>
                    </div>
                    <p className="mt-3" style={{ color: 'var(--text-secondary)', fontFamily: 'var(--font-mono)', fontSize: 14, letterSpacing: '0.08em' }}>
                        VALIDATION ACCURACY · HAM10000 TEST SET
                    </p>
                </motion.div>

                {/* Trust cards */}
                <div className="grid grid-cols-1 md:grid-cols-3 gap-5 mb-10">
                    {CARDS.map((c, i) => (
                        <motion.div key={i} initial={{ opacity: 0, y: 24 }} whileInView={{ opacity: 1, y: 0 }} viewport={{ once: true }} transition={{ delay: i * 0.1 }}
                            className="glass rounded-2xl p-6 card-hover">
                            <div className="w-10 h-10 rounded-xl flex items-center justify-center mb-4" style={{ background: 'rgba(59,130,246,0.1)', color: 'var(--accent-cyan)', border: '1px solid rgba(59,130,246,0.2)' }}>
                                {c.icon}
                            </div>
                            <h3 className="font-semibold mb-2" style={{ color: 'var(--text-primary)', fontSize: 15 }}>{c.title}</h3>
                            <p style={{ color: 'var(--text-muted)', fontSize: 13, lineHeight: 1.65 }}>{c.desc}</p>
                        </motion.div>
                    ))}
                </div>

                {/* Disclaimer pill */}
                <div className="flex justify-center">
                    <div className="px-5 py-3 rounded-xl text-sm text-center max-w-xl" style={{ background: 'rgba(245,158,11,0.07)', border: '1px solid rgba(245,158,11,0.25)', color: 'var(--text-secondary)', lineHeight: 1.6 }}>
                        ⚠ <strong style={{ color: 'var(--accent-amber)' }}>Medical Disclaimer:</strong> This tool is for informational purposes only. Always consult a licensed dermatologist for medical advice. AI analysis does not constitute a medical diagnosis.
                    </div>
                </div>
            </div>
        </section>
    )
}
