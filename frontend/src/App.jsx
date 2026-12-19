import { useState } from 'react'
import './App.css'

const api = import.meta.env.VITE_API_URL || 'http://127.0.0.1:8000'

export default function App() {
  const [result, setResult] = useState('')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  async function handleSubmit(event) {
    event.preventDefault()
    const review = event.currentTarget.elements.review.value.trim()
    setError('')
    setResult('')
    if (!review) {
      setError('Please enter a review.')
      return
    }
    setLoading(true)
    try {
      const response = await fetch(api + '/predict', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ review }),
      })
      const data = await response.json()
      if (!response.ok) {
        setError(typeof data.detail === 'string' ? data.detail : 'Check the review and try again.')
        return
      }
      setResult(data.prediction)
    } catch {
      setError('Could not reach the prediction API. Check that it is running.')
    } finally {
      setLoading(false)
    }
  }

  return (
    <main>
      <span className="eyebrow">Movie reviews · Text classification</span>
      <h1>Review sentiment</h1>
      <p>See whether a logistic regression model reads a review as positive or negative.</p>
      <form onSubmit={handleSubmit}>
        <label>English review
          <textarea name="review" placeholder="The cast was excellent, but the ending felt rushed."
            required disabled={loading} maxLength={20000} rows={6}
            onChange={() => { setResult(''); setError('') }} />
        </label>
        <button disabled={loading}>{loading ? 'Analyzing…' : 'Analyze review'}</button>
      </form>
      {error && <p role="alert">{error}</p>}
      {result && <p role="status" className={'result ' + result}>Prediction <strong>{result}</strong></p>}
      <p className="footnote">The model has two labels. It can miss sarcasm and mixed opinions.</p>
    </main>
  )
}
