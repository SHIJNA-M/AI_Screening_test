import React, { useState, useEffect } from 'react';
import axios from 'axios';

function AdminDashboard() {
  const [dashboardData, setDashboardData] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchDashboardData();
  }, []);

  const fetchDashboardData = async () => {
    try {
      const response = await axios.get('/api/admin/dashboard');
      setDashboardData(response.data);
      setLoading(false);
    } catch (error) {
      console.error('Error fetching dashboard data:', error);
      setLoading(false);
    }
  };

  if (loading) {
    return <div>Loading dashboard...</div>;
  }

  if (!dashboardData) {
    return <div>Error loading dashboard data</div>;
  }

  const { feedbacks, sentiment_summary, emotion_summary, total_feedbacks } = dashboardData;

  return (
    <div className="dashboard">
      <h2>Admin Dashboard</h2>
      
      <div className="summary-cards">
        <div className="summary-card">
          <h3>📊 Total Feedbacks</h3>
          <p style={{ color: '#183e4b' }}>{total_feedbacks}</p>
        </div>
        
        <div className="summary-card">
          <h3>😊 Positive Sentiment</h3>
          <p style={{ color: '#27ae60' }}>
            {sentiment_summary.positive}
          </p>
        </div>
        
        <div className="summary-card">
          <h3>😢 Negative Sentiment</h3>
          <p style={{ color: '#d74a49' }}>
            {sentiment_summary.negative}
          </p>
        </div>
        
        <div className="summary-card">
          <h3>😐 Neutral Sentiment</h3>
          <p style={{ color: '#8ba0a4' }}>
            {sentiment_summary.neutral}
          </p>
        </div>
      </div>

      {emotion_summary && Object.keys(emotion_summary).length > 0 && (
        <div className="summary-cards">
          <div className="summary-card" style={{ gridColumn: '1 / -1' }}>
            <h3>🎭 Emotion Distribution</h3>
            <div style={{ 
              display: 'grid', 
              gridTemplateColumns: 'repeat(auto-fit, minmax(120px, 1fr))', 
              gap: '20px', 
              marginTop: '20px' 
            }}>
              {Object.entries(emotion_summary).map(([emotion, count]) => {
                const emotionEmojis = {
                  'joy': '😊',
                  'love': '❤️',
                  'excitement': '🎉',
                  'sadness': '😢',
                  'anger': '😠',
                  'fear': '😨',
                  'surprise': '😲',
                  'disgust': '🤢',
                  'neutral': '😐'
                };
                return (
                  <div key={emotion} style={{ 
                    textAlign: 'center', 
                    padding: '20px 15px',
                    background: 'linear-gradient(135deg, rgba(234, 234, 234, 0.4) 0%, rgba(139, 160, 164, 0.2) 100%)',
                    borderRadius: '15px',
                    border: '1px solid rgba(139, 160, 164, 0.3)',
                    transition: 'all 0.3s ease'
                  }}>
                    <div style={{ fontSize: '32px', marginBottom: '8px' }}>
                      {emotionEmojis[emotion] || '😐'}
                    </div>
                    <div style={{ 
                      fontSize: '13px', 
                      textTransform: 'capitalize', 
                      marginBottom: '5px',
                      color: '#1b4552',
                      fontWeight: '600'
                    }}>
                      {emotion}
                    </div>
                    <div style={{ 
                      fontSize: '24px', 
                      fontWeight: '300',
                      color: '#183e4b'
                    }}>
                      {count}
                    </div>
                  </div>
                );
              })}
            </div>
          </div>
        </div>
      )}

      <div className="feedback-list">
        <h3>
          📝 User Feedback & Emotion Analysis
        </h3>
        
        {feedbacks.map((feedback) => (
          <div key={feedback.id} className="feedback-item">
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
              <div>
                <strong>{feedback.username}</strong>
                <span className="rating" style={{ marginLeft: '10px' }}>
                  {'★'.repeat(feedback.rating)}{'☆'.repeat(5 - feedback.rating)}
                </span>
              </div>
              <div style={{ display: 'flex', alignItems: 'center', gap: '10px' }}>
                {feedback.emotion_display && (
                  <span style={{ fontSize: '18px', fontWeight: 'bold' }}>
                    {feedback.emotion_display}
                  </span>
                )}
                <div>
                  <span className={`sentiment-${feedback.sentiment}`}>
                    {feedback.sentiment.toUpperCase()}
                  </span>
                  <small style={{ marginLeft: '10px', color: '#666' }}>
                    Score: {feedback.sentiment_score?.toFixed(2)}
                  </small>
                </div>
              </div>
            </div>
            
            <p style={{ margin: '10px 0', fontStyle: 'italic' }}>
              "{feedback.comment}"
            </p>
            
            <small style={{ color: '#666' }}>
              {new Date(feedback.created_at).toLocaleString()}
            </small>
          </div>
        ))}
        
        {feedbacks.length === 0 && (
          <div className="feedback-item">
            <p>No feedback submitted yet.</p>
          </div>
        )}
      </div>
    </div>
  );
}

export default AdminDashboard;