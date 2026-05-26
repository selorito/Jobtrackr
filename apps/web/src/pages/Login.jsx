import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { api } from '../services/api'

function Login() {
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const navigate = useNavigate()
  
const handleLogin = async () => {
  const result = await api.login(email, password)
  console.log('result:', result)
  localStorage.setItem('token', result.access_token)
  navigate('/dashboard')
}

  return (
    <div className="min-h-screen bg-gray-900 flex items-center justify-center">
      <div className="bg-gray-800 p-8 rounded-xl w-full max-w-md">
        <h1 className="text-white text-3xl font-bold mb-6">JobTrackr</h1>
        
        <input
          type="email"
          placeholder="Email"
          value={email}
          onChange={(e) => setEmail(e.target.value)}
          className="w-full bg-gray-700 text-white p-3 rounded-lg mb-4 outline-none"
        />
        
        <input
          type="password"
          placeholder="Şifre"
          value={password}
          onChange={(e) => setPassword(e.target.value)}
          className="w-full bg-gray-700 text-white p-3 rounded-lg mb-6 outline-none"
        />
        
        <button
          onClick={handleLogin}
          className="w-full bg-blue-600 hover:bg-blue-700 text-white p-3 rounded-lg font-semibold"
        >
          Giriş Yap
        </button>
      </div>
    </div>
  )
}

export default Login