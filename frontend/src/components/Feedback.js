import React, { useState } from 'react';
import axios from 'axios';

function Feedback({ user }) {
  const [formData, setFormData] = useState({
    rating: '',
    comment: ''
  });
  const [success, setSuccess] = useState('');
  const [sentimentResult, setSentimentResult] = useState(null);

  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value
    });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      const response = await axios.post('/api/feedback', {
        user_id: user.id,
        rating: parseInt(formData.rating),
        comment: formData.comment
      });
      
      setSuccess('Feedback submitted successfully!');
      setSentimentResult({
        sentiment: response.data.sentiment,
        sentiment_score: response.data.sentiment_score,
        emotion: response.data.emotion,
        emoji: response.data.emoji,
        emotion_display: response.data.emotion_display,
        detected_emotions: response.data.detected_emotions
      });
      
      setFormData({ rating: '', comment: '' });
    } catch (error) {
      console.error('Error submitting feedback:', error);
    }
  };

  return (
    <div className="form-container">
      <h2>Feedback Form</h2>
      <p>Welcome, {user.username}!</p>
      
      <form onSubmit={handleSubmit}>
        <div className="form-group">
          <label>Rating (1-5):</label>
          <select
            name="rating"
            value={formData.rating}
            onChange={handleChange}
            required
          >
            <option value="">Select Rating</option>
            <option value="1">1 - Very Poor</option>
            <option value="2">2 - Poor</option>
            <option value="3">3 - Average</option>
            <option value="4">4 - Good</option>
            <option value="5">5 - Excellent</option>
          </select>
        </div>
        
        <div className="form-group">
          <label>Comments:</label>
          <textarea
            name="comment"
            value={formData.comment}
            onChange={handleChange}
            placeholder="Please share your experience..."
            required
          />
        </div>
        
        <button type="submit" className="btn">Submit Feedback</button>
      </form>
      
      {success && <div className="success">{success}</div>}
      
      {sentimentResult && (
        <div className="emotion-analysis-box">
          <h4>🤖 AI Emotion Analysis Result</h4>
          <div className="emotion-display-large">
            {sentimentResult.emotion_display}
          </div>
          <p>Sentiment: <span className={`sentiment-${sentimentResult.sentiment}`}>
            {sentimentResult.sentiment.toUpperCase()}
          </span></p>
          <p>Confidence Score: <strong>{sentimentResult.sentiment_score.toFixed(2)}</strong></p>
          {sentimentResult.detected_emotions && sentimentResult.detected_emotions.length > 0 && (
            <div>
              <p><strong>🔍 All Detected Emotions:</strong></p>
              <div className="emotion-tags">
                {sentimentResult.detected_emotions.map((emotion, index) => (
                  <span key={index} className="emotion-tag">
                    {emotion.emoji} {emotion.emotion}
                  </span>
                ))}
              </div>
            </div>
          )}
        </div>
      )}
    </div>
  );
}

export default Feedback;