import { Link, useNavigate } from 'react-router-dom'
import { Microscope, LogOut, User, ChevronRight } from 'lucide-react'

export default function Navbar({ user, onLogout }) {
    const nav = useNavigate()
    const handleLogout = () => { onLogout(); nav('/') }

    return (
        <nav style={{ borderBottom: '1px solid var(--glass-border)', background: 'rgba(2, 8, 16, 0.8)', backdropFilter: 'blur(20px)', position: 'sticky', top: 0, zIndex: 100 }}>
            <div className="container flex items-center justify-between py-4">
                <Link to="/" className="flex items-center gap-2 no-underline">
                    <Microscope size={24} style={{ color: 'var(--accent-cyan)' }} />
                    <span className="font-display text-xl" style={{ color: 'var(--text-primary)' }}>DermAI</span>
                </Link>

                <div className="flex items-center gap-3">
                    {user ? (
                        <>
                            <div className="hidden sm:flex items-center gap-2 px-3 py-1.5 rounded-lg" style={{ background: 'var(--glass-fill)', border: '1px solid var(--glass-border)' }}>
                                <User size={14} style={{ color: 'var(--accent-cyan)' }} />
                                <span className="text-sm" style={{ color: 'var(--text-secondary)' }}>{user.email}</span>
                            </div>
                            <button onClick={handleLogout} className="btn-ghost py-2 px-3 text-sm flex items-center gap-1.5">
                                <LogOut size={14} /> Logout
                            </button>
                        </>
                    ) : (
                        <>
                            <Link to="/login" className="btn-ghost py-2 px-4 text-sm">Sign In</Link>
                            <Link to="/signup" className="btn-primary py-2 px-4 text-sm flex items-center gap-1.5">Get Started <ChevronRight size={14} /></Link>
                        </>
                    )}
                </div>
            </div>
        </nav>
    )
}
