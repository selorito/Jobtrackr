const API_URL = 'http://127.0.0.1:8000'

export const api = {
  async login(email, password) {
    const response = await fetch(`${API_URL}/auth/login`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ email, password })
    })
    return response.json()
  },

  async register(email, password, fullName) {
    const response = await fetch(`${API_URL}/auth/register`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ email, password, full_name: fullName })
    })
    return response.json()
  }, // <-- Buradaki virgül eksikti, eklendi!

  async getApplications(token) {
    const response = await fetch(`${API_URL}/applications/`, {
      headers: { 'Authorization': `Bearer ${token}` }
    })
    return response.json()
  }
}