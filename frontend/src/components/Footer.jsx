import { Microscope } from 'lucide-react'
import { Link } from 'react-router-dom'

export default function Footer() {
    return (
        <footer style={{ borderTop: '1px solid rgba(255,255,255,0.06)', background: 'var(--bg-void)', padding: '48px 24px 32px' }}>
            <div className="container">
                <div className="grid grid-cols-1 sm:grid-cols-3 gap-8 mb-10">
                    {/* Brand */}
                    <div>
                        <div className="flex items-center gap-2 mb-3">
                            <Microscope size={20} style={{ color: 'var(--accent-cyan)' }} />
                            <span className="font-display text-lg" style={{ color: 'var(--text-primary)' }}>DermAI</span>
                        </div>
                        <p style={{ color: 'var(--text-muted)', fontSize: 13, lineHeight: 1.6, maxWidth: 240 }}>
                            Precision skin lesion analysis powered by deep learning. For research and informational use only.
                        </p>
                    </div>

                    {/* Navigation */}
                    <div>
                        <p className="font-mono text-xs uppercase tracking-widest mb-4" style={{ color: 'var(--text-muted)' }}>Navigation</p>
                        <ul className="flex flex-col gap-2">
                            {[['/', 'Home'], ['/analyze', 'Analyze'], ['#how-it-works', 'How It Works']].map(([href, label]) => (
                                <li key={label}>
                                    <a href={href} style={{ color: 'var(--text-secondary)', fontSize: 14, textDecoration: 'none' }} className="hover:text-white transition-colors">{label}</a>
                                </li>
                            ))}
                        </ul>
                    </div>

                    {/* Legal */}
                    <div>
                        <p className="font-mono text-xs uppercase tracking-widest mb-4" style={{ color: 'var(--text-muted)' }}>Legal</p>
                        <ul className="flex flex-col gap-2">
                            {['Privacy Policy', 'Terms of Use', 'Medical Disclaimer'].map(label => (
                                <li key={label}><span style={{ color: 'var(--text-muted)', fontSize: 14, cursor: 'default' }}>{label}</span></li>
                            ))}
                        </ul>
                    </div>
                </div>

                <div style={{ borderTop: '1px solid rgba(255,255,255,0.04)', paddingTop: 24 }} className="flex flex-col sm:flex-row items-center justify-between gap-3">
                    <p className="font-mono text-xs" style={{ color: 'var(--text-muted)' }}>© {new Date().getFullYear()} DermAI · Not a medical device</p>
                    <p className="font-mono text-xs" style={{ color: 'var(--text-muted)' }}>Trained on HAM10000 · ResNet50 + GradCAM + Metadata Risk Model</p>
                </div>
            </div>
        </footer>
    )
}
