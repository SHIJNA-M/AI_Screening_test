from textblob import TextBlob
import pandas as pd
import os
import re

class SentimentAnalyzer:
    def __init__(self):
        self.model_trained = False
        self.load_training_data()
        self.setup_emotion_mapping()
    
    def setup_emotion_mapping(self):
        """Setup emotion keywords and their corresponding emojis"""
        self.emotion_keywords = {
            'joy': {
                'keywords': ['happy', 'joy', 'excited', 'amazing', 'wonderful', 'fantastic', 'great', 'excellent', 'love', 'awesome', 'brilliant', 'perfect', 'delighted', 'thrilled', 'cheerful'],
                'emoji': '😊',
                'intensity': 'high'
            },
            'love': {
                'keywords': ['love', 'adore', 'cherish', 'treasure', 'heart', 'romantic', 'affection', 'caring'],
                'emoji': '❤️',
                'intensity': 'high'
            },
            'excitement': {
                'keywords': ['excited', 'thrilled', 'pumped', 'energetic', 'enthusiastic', 'eager'],
                'emoji': '🎉',
                'intensity': 'high'
            },
            'sadness': {
                'keywords': ['sad', 'depressed', 'unhappy', 'miserable', 'gloomy', 'melancholy', 'disappointed', 'heartbroken', 'sorrowful'],
                'emoji': '😢',
                'intensity': 'medium'
            },
            'anger': {
                'keywords': ['angry', 'furious', 'mad', 'rage', 'hate', 'annoyed', 'irritated', 'frustrated', 'outraged', 'livid'],
                'emoji': '😠',
                'intensity': 'high'
            },
            'fear': {
                'keywords': ['scared', 'afraid', 'terrified', 'anxious', 'worried', 'nervous', 'frightened', 'panic'],
                'emoji': '😨',
                'intensity': 'medium'
            },
            'surprise': {
                'keywords': ['surprised', 'shocked', 'amazed', 'astonished', 'stunned', 'bewildered'],
                'emoji': '😲',
                'intensity': 'medium'
            },
            'disgust': {
                'keywords': ['disgusted', 'revolted', 'repulsed', 'sickened', 'appalled', 'horrible', 'terrible', 'awful'],
                'emoji': '🤢',
                'intensity': 'medium'
            },
            'neutral': {
                'keywords': ['okay', 'fine', 'average', 'normal', 'regular', 'standard', 'typical'],
                'emoji': '😐',
                'intensity': 'low'
            }
        }
    
    def load_training_data(self):
        """Load training data from CSV if available"""
        try:
            csv_path = os.path.join(os.path.dirname(__file__), '..', 'EmotionDetection.csv')
            if os.path.exists(csv_path):
                self.training_data = pd.read_csv(csv_path)
                print(f"Loaded training data with {len(self.training_data)} samples")
            else:
                print("No training data found, using TextBlob default model")
        except Exception as e:
            print(f"Error loading training data: {e}")
    
    def detect_emotion_from_keywords(self, text):
        """Detect specific emotions based on keywords"""
        text_lower = text.lower()
        detected_emotions = []
        
        for emotion, data in self.emotion_keywords.items():
            for keyword in data['keywords']:
                if keyword in text_lower:
                    detected_emotions.append({
                        'emotion': emotion,
                        'emoji': data['emoji'],
                        'intensity': data['intensity'],
                        'keyword_found': keyword
                    })
                    break  # Only count each emotion once per text
        
        return detected_emotions
    
    def analyze_sentiment(self, text):
        """
        Analyze sentiment of given text
        Returns: (sentiment_label, sentiment_score)
        """
        try:
            # Use TextBlob for sentiment analysis
            blob = TextBlob(text)
            polarity = blob.sentiment.polarity
            
            # Classify sentiment based on polarity
            if polarity > 0.1:
                sentiment = 'positive'
            elif polarity < -0.1:
                sentiment = 'negative'
            else:
                sentiment = 'neutral'
            
            return sentiment, polarity
            
        except Exception as e:
            print(f"Error in sentiment analysis: {e}")
            return 'neutral', 0.0
    
    def get_emotion_details(self, text):
        """
        Get detailed emotion analysis with emotions and emojis
        Returns: dictionary with sentiment details including emotions
        """
        sentiment, score = self.analyze_sentiment(text)
        detected_emotions = self.detect_emotion_from_keywords(text)
        
        blob = TextBlob(text)
        subjectivity = blob.sentiment.subjectivity
        
        # Get primary emotion (most intense or first detected)
        primary_emotion = None
        primary_emoji = '😐'  # Default neutral
        
        if detected_emotions:
            # Sort by intensity and pick the first high-intensity emotion, or just the first one
            high_intensity = [e for e in detected_emotions if e['intensity'] == 'high']
            primary_emotion_data = high_intensity[0] if high_intensity else detected_emotions[0]
            primary_emotion = primary_emotion_data['emotion']
            primary_emoji = primary_emotion_data['emoji']
        else:
            # Fallback to sentiment-based emotion
            if sentiment == 'positive':
                primary_emotion = 'joy'
                primary_emoji = '😊'
            elif sentiment == 'negative':
                primary_emotion = 'sadness'
                primary_emoji = '😢'
            else:
                primary_emotion = 'neutral'
                primary_emoji = '😐'
        
        return {
            'sentiment': sentiment,
            'polarity': score,
            'subjectivity': subjectivity,
            'confidence': abs(score),
            'text_length': len(text),
            'word_count': len(text.split()),
            'primary_emotion': primary_emotion,
            'primary_emoji': primary_emoji,
            'detected_emotions': detected_emotions,
            'emotion_display': f"{primary_emoji} {primary_emotion.title()}"
        }
    
    def batch_analyze(self, texts):
        """
        Analyze sentiment for multiple texts
        Returns: list of sentiment results
        """
        results = []
        for text in texts:
            sentiment, score = self.analyze_sentiment(text)
            results.append({
                'text': text,
                'sentiment': sentiment,
                'score': score
            })
        return results