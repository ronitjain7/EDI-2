import Navbar from '../components/Navbar'
import Hero from '../components/Hero'
import HowItWorks from '../components/HowItWorks'
import TrustSection from '../components/TrustSection'
import Footer from '../components/Footer'
import { Link } from 'react-router-dom'
import { Microscope } from 'lucide-react'

export default function HomePage({ user, onLogout }) {
    return (
        <div style={{ background: 'var(--bg-void)', minHeight: '100vh' }}>
            <Navbar user={user} onLogout={onLogout} />
            <main>
                <Hero user={user} />

                {/* Quick CTA bridge */}
                <div className="section" style={{ padding: '40px 24px', background: 'var(--bg-surface)', borderTop: '1px solid var(--glass-border)', borderBottom: '1px solid var(--glass-border)' }}>
                    <div className="container text-center">
                        <Link to={user ? '/analyze' : '/signup'} className="btn-primary inline-flex" style={{ fontSize: 16, padding: '15px 40px' }}>
                            <Microscope size={18} /> {user ? 'Go to Analyzer' : 'Start Free Analysis'}
                        </Link>
                    </div>
                </div>

                <HowItWorks />
                <TrustSection />
            </main>
            <Footer />
        </div>
    )
}
