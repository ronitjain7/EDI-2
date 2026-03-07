import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import Navbar from '../components/Navbar'
import UploadInterface from '../components/UploadInterface'
import ResultsPanel from '../components/ResultsPanel'
import HowItWorks from '../components/HowItWorks'
import TrustSection from '../components/TrustSection'
import Footer from '../components/Footer'

export default function AnalyzePage({ user, onLogout }) {
    const [result, setResult] = useState(null)
    const nav = useNavigate()

    const handleResult = (data) => {
        setResult(data)
        window.scrollTo({ top: 0, behavior: 'smooth' })
    }

    const handleReset = () => setResult(null)

    return (
        <div style={{ background: 'var(--bg-void)', minHeight: '100vh' }}>
            <Navbar user={user} onLogout={onLogout} />
            <main>
                {result
                    ? <ResultsPanel result={result} onReset={handleReset} />
                    : <UploadInterface onResult={handleResult} />
                }
                <HowItWorks />
                <TrustSection />
            </main>
            <Footer />
        </div>
    )
}
