import requests
import json

BASE_URL = "http://localhost:5000/api"

def test_emotion_feedback():
    """Test different emotions with feedback"""
    
   
    test_cases = [
        {
            "user_id": 1,
            "rating": 5,
            "comment": "I am so happy and excited about this amazing application! It brings me joy and I love using it every day.",
            "expected_emotions": ["joy", "excitement", "love"]
        },
        {
            "user_id": 1,
            "rating": 1,
            "comment": "I hate this terrible application. It makes me angry and frustrated. This is awful and disgusting.",
            "expected_emotions": ["anger", "disgust"]
        },
        {
            "user_id": 1,
            "rating": 2,
            "comment": "I feel sad and disappointed about this experience. It's heartbreaking how bad this is.",
            "expected_emotions": ["sadness"]
        },
        {
            "user_id": 1,
            "rating": 4,
            "comment": "I was surprised by how good this turned out to be. Amazing results!",
            "expected_emotions": ["surprise", "joy"]
        },
        {
            "user_id": 1,
            "rating": 3,
            "comment": "This is okay, nothing special. Just average and normal functionality.",
            "expected_emotions": ["neutral"]
        },
        {
            "user_id": 1,
            "rating": 1,
            "comment": "I'm scared and worried about using this. It makes me anxious and afraid.",
            "expected_emotions": ["fear"]
        }
    ]
    
    print("=== Testing Emotion Detection with Emojis ===\n")
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"Test {i}: {test_case['comment'][:50]}...")
        
        try:
            response = requests.post(f"{BASE_URL}/feedback", json={
                "user_id": test_case["user_id"],
                "rating": test_case["rating"],
                "comment": test_case["comment"]
            })
            
            if response.status_code == 201:
                data = response.json()
                print(f"✅ Status: {response.status_code}")
                print(f"🎭 Emotion Display: {data.get('emotion_display', 'N/A')}")
                print(f"😊 Primary Emotion: {data.get('emotion', 'N/A')}")
                print(f"📊 Sentiment: {data.get('sentiment', 'N/A')} (Score: {data.get('sentiment_score', 0):.2f})")
                
                detected = data.get('detected_emotions', [])
                if detected:
                    emotions_str = ', '.join([f"{e['emoji']} {e['emotion']}" for e in detected])
                    print(f"🔍 Detected Emotions: {emotions_str}")
                else:
                    print("🔍 No specific emotions detected")
                    
            else:
                print(f"❌ Error: {response.status_code} - {response.text}")
                
        except Exception as e:
            print(f"❌ Connection Error: {e}")
        
        print("-" * 60)

def test_admin_dashboard():
    """Test admin dashboard with emotion data"""
    print("\n=== Testing Admin Dashboard with Emotions ===\n")
    
    try:
        response = requests.get(f"{BASE_URL}/admin/dashboard")
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Dashboard loaded successfully")
            print(f"📊 Total Feedbacks: {data.get('total_feedbacks', 0)}")
            
            
            sentiment_summary = data.get('sentiment_summary', {})
            print(f"😊 Positive: {sentiment_summary.get('positive', 0)}")
            print(f"😢 Negative: {sentiment_summary.get('negative', 0)}")
            print(f"😐 Neutral: {sentiment_summary.get('neutral', 0)}")
            
       
            emotion_summary = data.get('emotion_summary', {})
            if emotion_summary:
                print(f"\n🎭 Emotion Distribution:")
                emotion_emojis = {
                    'joy': '😊', 'love': '❤️', 'excitement': '🎉',
                    'sadness': '😢', 'anger': '😠', 'fear': '😨',
                    'surprise': '😲', 'disgust': '🤢', 'neutral': '😐'
                }
                for emotion, count in emotion_summary.items():
                    emoji = emotion_emojis.get(emotion, '😐')
                    print(f"   {emoji} {emotion.title()}: {count}")
            
           
            feedbacks = data.get('feedbacks', [])
            if feedbacks:
                print(f"\n📝 Recent Feedback (showing last 3):")
                for feedback in feedbacks[-3:]:
                    emotion_display = feedback.get('emotion_display', '😐 Neutral')
                    comment = feedback.get('comment', '')[:50] + "..." if len(feedback.get('comment', '')) > 50 else feedback.get('comment', '')
                    print(f"   {emotion_display} - \"{comment}\" - {feedback.get('username', 'Unknown')}")
                    
        else:
            print(f"❌ Error: {response.status_code} - {response.text}")
            
    except Exception as e:
        print(f"❌ Connection Error: {e}")

if __name__ == "__main__":
  


    test_emotion_feedback()
    
    test_admin_dashboard()