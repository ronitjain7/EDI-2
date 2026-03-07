import axios from 'axios'

const api = axios.create({ baseURL: '/' })

// Attach JWT token to every request
api.interceptors.request.use((config) => {
    const token = localStorage.getItem('token')
    if (token) config.headers.Authorization = `Bearer ${token}`
    return config
})

export const signup = (data) => api.post('/auth/signup', data)
export const login = (data) => api.post('/auth/login', data)

export const analyze = (formData, onUploadProgress) =>
    api.post('/analyze', formData, {
        headers: { 'Content-Type': 'multipart/form-data' },
        onUploadProgress,
    })

export const getMyScans = () => api.get('/users/me/scans')

export default api
