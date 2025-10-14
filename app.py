import streamlit as st
import random
import time

# Page setup
st.set_page_config(page_title="ChatLift", page_icon="🤗")

st.title("ChatLift - Your Mental Health Companion 🤗")
st.write("I'm here to listen and help you feel better!")

# Important warning
st.warning("**Note:** I'm an AI companion, not a professional therapist. For crises, contact 988 (Suicide Prevention) or text HOME to 741741.")

# Initialize chat
if 'messages' not in st.session_state:
    st.session_state.messages = []

# Show chat history
for message in st.session_state.messages:
    if message["role"] == "user":
        st.write(f"**You:** {message['content']}")
    else:
        st.write(f"**ChatLift:** {message['content']}")

# User input
user_input = st.text_input("How are you feeling today?")

# Bot responses
wellness_tips = {
    'stress': [
        "🧘 Try deep breathing: Inhale 4s, hold 4s, exhale 6s. Repeat 5 times.",
        "🎵 Listen to calming music for 10 minutes.",
        "📝 Write down what's bothering you in a journal."
    ],
    'sad': [
        "🎶 Play your favorite uplifting song!",
        "📞 Text a friend just to say hello.",
        "🌞 Step outside for 5 minutes of fresh air."
    ],
    'anxious': [
        "🌳 Name 5 things you can see around you right now.",
        "💧 Splash cold water on your face.",
        "📦 Try box breathing: 4-4-4-4 (inhale-hold-exhale-hold)."
    ],
    'tired': [
        "😴 Take a 20-minute power nap if possible.",
        "💧 Drink a glass of cold water and stretch.",
        "🚶 Take a quick 5-minute walk."
    ]
}

if user_input:
    # Add user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    
    # Simple mood detection
    user_text = user_input.lower()
    
    if any(word in user_text for word in ['stress', 'overwhelm', 'pressure']):
        mood = 'stress'
    elif any(word in user_text for word in ['sad', 'down', 'depress', 'lonely']):
        mood = 'sad'
    elif any(word in user_text for word in ['anxious', 'worry', 'nervous', 'panic']):
        mood = 'anxious'
    elif any(word in user_text for word in ['tired', 'exhaust', 'fatigue', 'sleep']):
        mood = 'tired'
    else:
        mood = 'general'
    
    # Crisis detection
    if any(word in user_text for word in ['suicide', 'kill myself', 'end it all']):
        response = "🚨 **Please contact these resources now:**\n• 988 Suicide Prevention Lifeline\n• Text HOME to 741741\n• Emergency: 911\nYou are not alone - help is available."
    else:
        if mood in wellness_tips:
            response = f"I understand you're feeling {mood}. That's completely valid. 💙\n\n**Try this:** {random.choice(wellness_tips[mood])}"
        else:
            response = "Thanks for sharing. Remember to be kind to yourself today. 🌟\n\n**Quick wellness tip:** Take 3 deep breaths and drink some water!"
    
    # Add bot response
    st.session_state.messages.append({"role": "assistant", "content": response})
    
    # Refresh to show new messages
    st.rerun()

# Quick action buttons
st.write("---")
st.write("**Quick Help:**")
col1, col2, col3 = st.columns(3)
with col1:
    if st.button("😌 Breathing Guide"):
        st.info("4-7-8 Breathing: Inhale 4s, Hold 7s, Exhale 8s")
with col2:
    if st.button("🎵 Music Break"):
        st.info("Try: Calm piano, lo-fi, or nature sounds")
with col3:
    if st.button("🆘 Crisis Help"):
        st.error("988 Suicide Prevention\nText HOME to 741741")

# Clear chat
if st.button("🔄 Clear Chat"):
    st.session_state.messages = []
    st.rerun()