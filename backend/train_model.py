#!/usr/bin/env python3
"""
Model Training Script for Emotion Detection
This script trains a sentiment analysis model using the EmotionDetection.csv dataset
"""

import os
import sys
from sentiment.model_trainer import EmotionModelTrainer

def main():
    print("=== AI Screening Test - Model Training ===\n")
    
    # Initialize trainer
    trainer = EmotionModelTrainer()
    
    # Check if CSV file exists
    csv_path = os.path.join(os.path.dirname(__file__), 'EmotionDetection.csv')
    
    if not os.path.exists(csv_path):
        print(f"Warning: EmotionDetection.csv not found at {csv_path}")
        print("The system will use TextBlob's default sentiment analysis.")
        print("\nTo use custom training:")
        print("1. Add your EmotionDetection.csv file to the backend folder")
        print("2. Run this script again")
        return
    
    print(f"Found training data: {csv_path}")
    print("Starting model training...\n")
    
    # Train the model
    success = trainer.train_model(csv_path)
    
    if success:
        print("\n✅ Model training completed successfully!")
        print("The trained model will be used for sentiment analysis.")
    else:
        print("\n❌ Model training failed!")
        print("The system will fall back to TextBlob's default sentiment analysis.")

if __name__ == "__main__":
    main()