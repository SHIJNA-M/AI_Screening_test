#!/usr/bin/env python3
"""
Setup script for AI Screening Test Project
This script sets up the project with organized folder structure
"""

import os
import subprocess
import sys

def install_dependencies():
    """Install Python dependencies"""
    print("Installing Python dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Python dependencies installed successfully!")
        return True
    except subprocess.CalledProcessError:
        print("❌ Failed to install Python dependencies")
        return False

def setup_database():
    """Initialize the database"""
    print("Setting up database...")
    try:
        # Import here to avoid import errors before dependencies are installed
        from backend.models.database import db
        from backend.app import app
        
        with app.app_context():
            db.create_all()
        print("✅ Database initialized successfully!")
        return True
    except Exception as e:
        print(f"❌ Database setup failed: {e}")
        return False

def create_sample_data():
    """Create sample CSV data for training"""
    csv_content = """Text,Emotion
I am so happy today,joy
This is amazing and wonderful,joy
I love this application,joy
Great job on this project,joy
Excellent work and fantastic results,joy
I feel sad about this,sadness
This is terrible and awful,sadness
I hate this so much,anger
This makes me very angry,anger
I am disappointed with the results,sadness
This is okay I guess,neutral
Not bad but not great either,neutral
It's an average experience,neutral
This is fine,neutral
Nothing special about this,neutral
I am excited about this opportunity,joy
This brings me so much happiness,joy
Wonderful experience overall,joy
This is the worst thing ever,anger
I am furious about this situation,anger"""

    csv_path = os.path.join("backend", "sample_emotions.csv")
    try:
        with open(csv_path, 'w', encoding='utf-8') as f:
            f.write(csv_content)
        print(f"✅ Sample training data created at {csv_path}")
        return True
    except Exception as e:
        print(f"❌ Failed to create sample data: {e}")
        return False

def main():
    print("=== AI Screening Test Project Setup ===\n")
    
    # Check if we're in the right directory
    if not os.path.exists("backend") or not os.path.exists("frontend"):
        print("❌ Please run this script from the project root directory")
        return
    
    # Install dependencies
    if not install_dependencies():
        return
    
    # Create sample data
    create_sample_data()
    
    # Setup database
    if not setup_database():
        return
    
    print("\n🎉 Project setup completed successfully!")
    print("\nNext steps:")
    print("1. Start the backend: cd backend && python app.py")
    print("2. Start the frontend: cd frontend && npm install && npm start")
    print("3. Access the app at http://localhost:3000")
    print("4. Admin login: admin / admin123")

if __name__ == "__main__":
    main()