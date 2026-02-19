from flask import Flask, request, jsonify
from flask_cors import CORS
import bcrypt
import os

# Import from organized modules
from models.database import db, User, Feedback
from sentiment.analyzer import SentimentAnalyzer

app = Flask(__name__)
CORS(app)

# Database configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///screening_test.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)

# Initialize sentiment analyzer
sentiment_analyzer = SentimentAnalyzer()

# Routes
@app.route('/api/signup', methods=['POST'])
def signup():
    data = request.get_json()
    
    # Check if user exists
    if User.query.filter_by(username=data['username']).first():
        return jsonify({'error': 'Username already exists'}), 400
    
    if User.query.filter_by(email=data['email']).first():
        return jsonify({'error': 'Email already exists'}), 400
    
    # Hash password
    hashed_password = bcrypt.hashpw(data['password'].encode('utf-8'), bcrypt.gensalt())
    
    # Create new user
    user = User(
        username=data['username'],
        email=data['email'],
        password=hashed_password.decode('utf-8')
    )
    
    db.session.add(user)
    db.session.commit()
    
    return jsonify({'message': 'User created successfully', 'user_id': user.id}), 201

@app.route('/api/signin', methods=['POST'])
def signin():
    data = request.get_json()
    
    user = User.query.filter_by(username=data['username']).first()
    
    if user and bcrypt.checkpw(data['password'].encode('utf-8'), user.password.encode('utf-8')):
        return jsonify({'message': 'Login successful', 'user_id': user.id}), 200
    
    return jsonify({'error': 'Invalid credentials'}), 401

@app.route('/api/feedback', methods=['POST'])
def submit_feedback():
    data = request.get_json()
    
    # Get detailed emotion analysis with emojis
    emotion_details = sentiment_analyzer.get_emotion_details(data['comment'])
    
    feedback = Feedback(
        user_id=data['user_id'],
        rating=data['rating'],
        comment=data['comment'],
        sentiment=emotion_details['sentiment'],
        sentiment_score=emotion_details['polarity'],
        primary_emotion=emotion_details['primary_emotion'],
        primary_emoji=emotion_details['primary_emoji'],
        emotion_display=emotion_details['emotion_display']
    )
    
    db.session.add(feedback)
    db.session.commit()
    
    return jsonify({
        'message': 'Feedback submitted successfully',
        'sentiment': emotion_details['sentiment'],
        'sentiment_score': emotion_details['polarity'],
        'emotion': emotion_details['primary_emotion'],
        'emoji': emotion_details['primary_emoji'],
        'emotion_display': emotion_details['emotion_display'],
        'detected_emotions': emotion_details['detected_emotions']
    }), 201

@app.route('/api/feedback/detailed', methods=['POST'])
def submit_detailed_feedback():
    """Enhanced feedback endpoint with detailed emotion analysis"""
    data = request.get_json()
    
    # Get detailed emotion analysis
    emotion_details = sentiment_analyzer.get_emotion_details(data['comment'])
    
    feedback = Feedback(
        user_id=data['user_id'],
        rating=data['rating'],
        comment=data['comment'],
        sentiment=emotion_details['sentiment'],
        sentiment_score=emotion_details['polarity']
    )
    
    db.session.add(feedback)
    db.session.commit()
    
    return jsonify({
        'message': 'Feedback submitted successfully',
        'emotion_analysis': emotion_details
    }), 201

@app.route('/api/admin/login', methods=['POST'])
def admin_login():
    data = request.get_json()
    
    # Static admin credentials
    if data['username'] == 'admin' and data['password'] == 'admin123':
        return jsonify({'message': 'Admin login successful'}), 200
    
    return jsonify({'error': 'Invalid admin credentials'}), 401

@app.route('/api/admin/dashboard', methods=['GET'])
def admin_dashboard():
    # Get all feedback with sentiment analysis
    feedbacks = db.session.query(
        Feedback, User.username
    ).join(User).all()
    
    dashboard_data = []
    sentiment_summary = {'positive': 0, 'negative': 0, 'neutral': 0}
    emotion_summary = {}
    
    for feedback, username in feedbacks:
        dashboard_data.append({
            'id': feedback.id,
            'username': username,
            'rating': feedback.rating,
            'comment': feedback.comment,
            'sentiment': feedback.sentiment,
            'sentiment_score': feedback.sentiment_score,
            'primary_emotion': feedback.primary_emotion,
            'primary_emoji': feedback.primary_emoji,
            'emotion_display': feedback.emotion_display,
            'created_at': feedback.created_at.isoformat()
        })
        sentiment_summary[feedback.sentiment] += 1
        
        # Count emotions
        if feedback.primary_emotion:
            emotion_summary[feedback.primary_emotion] = emotion_summary.get(feedback.primary_emotion, 0) + 1
    
    return jsonify({
        'feedbacks': dashboard_data,
        'sentiment_summary': sentiment_summary,
        'emotion_summary': emotion_summary,
        'total_feedbacks': len(dashboard_data)
    }), 200

@app.route('/api/admin/analytics', methods=['GET'])
def admin_analytics():
    """Enhanced analytics endpoint"""
    feedbacks = Feedback.query.all()
    
    if not feedbacks:
        return jsonify({
            'message': 'No feedback data available',
            'analytics': {}
        }), 200
    
    # Calculate analytics
    total_feedbacks = len(feedbacks)
    avg_rating = sum(f.rating for f in feedbacks) / total_feedbacks
    
    sentiment_counts = {'positive': 0, 'negative': 0, 'neutral': 0}
    rating_distribution = {1: 0, 2: 0, 3: 0, 4: 0, 5: 0}
    
    for feedback in feedbacks:
        sentiment_counts[feedback.sentiment] += 1
        rating_distribution[feedback.rating] += 1
    
    analytics = {
        'total_feedbacks': total_feedbacks,
        'average_rating': round(avg_rating, 2),
        'sentiment_distribution': sentiment_counts,
        'rating_distribution': rating_distribution,
        'sentiment_percentages': {
            k: round((v / total_feedbacks) * 100, 1) 
            for k, v in sentiment_counts.items()
        }
    }
    
    return jsonify({'analytics': analytics}), 200

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)