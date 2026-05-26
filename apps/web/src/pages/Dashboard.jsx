import { useState, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import useAuth from '../hooks/useAuth'
import { api } from '../services/api'

function Dashboard() {
  const token = useAuth()
  const navigate = useNavigate()
  const [applications, setApplications] = useState([])

useEffect(() => {
    console.log('token:', token)
    if (token) {
      api.getApplications(token).then(data => {
        console.log('data:', data)
        setApplications(data)
      })
    }
  }, [token])
  return (
    <div className="min-h-screen bg-gray-900 p-8">
      <h1 className="text-white text-3xl font-bold mb-6">Dashboard</h1>
      
      <div className="grid gap-4">
        {applications.map(app => (
          <div key={app.id} className="bg-gray-800 p-4 rounded-lg">
            <h2 className="text-white font-semibold">{app.company}</h2>
            <p className="text-gray-400">{app.position}</p>
            <span className="text-blue-400 text-sm">{app.status}</span>
          </div>
        ))}
      </div>
    </div>
  )
}

export default Dashboard