import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
import joblib
import os

class EmotionModelTrainer:
    def __init__(self):
        self.vectorizer = TfidfVectorizer(max_features=5000, stop_words='english')
        self.model = LogisticRegression(random_state=42)
        self.is_trained = False
    
    def load_data(self, csv_path=None):
        """Load emotion detection dataset"""
        if csv_path is None:
            csv_path = os.path.join(os.path.dirname(__file__), '..', 'EmotionDetection.csv')
        
        try:
            df = pd.read_csv(csv_path)
            print(f"Dataset loaded: {df.shape}")
            print(f"Columns: {df.columns.tolist()}")
            return df
        except Exception as e:
            print(f"Error loading dataset: {e}")
            return None
    
    def preprocess_data(self, df):
        """Preprocess the emotion dataset"""
        # Assuming the CSV has columns like 'text' and 'emotion' or 'sentiment'
        # Adjust column names based on your CSV structure
        
        if 'Text' in df.columns:
            text_col = 'Text'
        elif 'text' in df.columns:
            text_col = 'text'
        else:
            text_col = df.columns[0]  # Use first column as text
        
        if 'Emotion' in df.columns:
            label_col = 'Emotion'
        elif 'emotion' in df.columns:
            label_col = 'emotion'
        elif 'sentiment' in df.columns:
            label_col = 'sentiment'
        else:
            label_col = df.columns[1]  # Use second column as label
        
        # Clean and prepare data
        df = df.dropna(subset=[text_col, label_col])
        
        # Map emotions to sentiment categories
        emotion_to_sentiment = {
            'joy': 'positive',
            'happiness': 'positive',
            'love': 'positive',
            'excitement': 'positive',
            'sadness': 'negative',
            'anger': 'negative',
            'fear': 'negative',
            'disgust': 'negative',
            'surprise': 'neutral',
            'neutral': 'neutral'
        }
        
        # Convert emotions to sentiment if needed
        df['sentiment'] = df[label_col].str.lower().map(emotion_to_sentiment).fillna('neutral')
        
        return df[text_col].values, df['sentiment'].values
    
    def train_model(self, csv_path=None):
        """Train the emotion detection model"""
        df = self.load_data(csv_path)
        if df is None:
            return False
        
        try:
            texts, labels = self.preprocess_data(df)
            
            # Split data
            X_train, X_test, y_train, y_test = train_test_split(
                texts, labels, test_size=0.2, random_state=42, stratify=labels
            )
            
            # Vectorize text
            X_train_vec = self.vectorizer.fit_transform(X_train)
            X_test_vec = self.vectorizer.transform(X_test)
            
            # Train model
            self.model.fit(X_train_vec, y_train)
            
            # Evaluate
            y_pred = self.model.predict(X_test_vec)
            accuracy = accuracy_score(y_test, y_pred)
            
            print(f"Model trained successfully!")
            print(f"Accuracy: {accuracy:.4f}")
            print("\nClassification Report:")
            print(classification_report(y_test, y_pred))
            
            self.is_trained = True
            self.save_model()
            
            return True
            
        except Exception as e:
            print(f"Error training model: {e}")
            return False
    
    def save_model(self):
        """Save trained model and vectorizer"""
        model_dir = os.path.join(os.path.dirname(__file__), 'trained_models')
        os.makedirs(model_dir, exist_ok=True)
        
        joblib.dump(self.model, os.path.join(model_dir, 'emotion_model.pkl'))
        joblib.dump(self.vectorizer, os.path.join(model_dir, 'vectorizer.pkl'))
        print("Model saved successfully!")
    
    def load_model(self):
        """Load pre-trained model"""
        model_dir = os.path.join(os.path.dirname(__file__), 'trained_models')
        model_path = os.path.join(model_dir, 'emotion_model.pkl')
        vectorizer_path = os.path.join(model_dir, 'vectorizer.pkl')
        
        try:
            self.model = joblib.load(model_path)
            self.vectorizer = joblib.load(vectorizer_path)
            self.is_trained = True
            print("Model loaded successfully!")
            return True
        except Exception as e:
            print(f"Error loading model: {e}")
            return False
    
    def predict_sentiment(self, text):
        """Predict sentiment for given text"""
        if not self.is_trained:
            if not self.load_model():
                return 'neutral', 0.0
        
        try:
            text_vec = self.vectorizer.transform([text])
            prediction = self.model.predict(text_vec)[0]
            probabilities = self.model.predict_proba(text_vec)[0]
            confidence = max(probabilities)
            
            return prediction, confidence
        except Exception as e:
            print(f"Error in prediction: {e}")
            return 'neutral', 0.0