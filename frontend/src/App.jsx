import { useEffect, useState } from 'react'

export default function App() {
  const [health, setHealth] = useState(null)

  useEffect(() => {
    fetch('/api/health')
      .then((res) => res.json())
      .then(setHealth)
      .catch(() => setHealth({ status: 'unreachable' }))
  }, [])

  return (
    <main style={{ fontFamily: 'system-ui, sans-serif', padding: '2rem' }}>
      <h1>Binge Buddy</h1>
      <p>Track your shows. Find what to watch together.</p>
      <p>
        Backend: {health ? health.status : 'checking…'}
        {health?.database && ` · Database: ${health.database}`}
      </p>
    </main>
  )
}
