import streamlit as st
import random
from textblob import TextBlob

# Simple page setup
st.set_page_config(page_title="ChatLift", page_icon="🤗")

st.title("🤗 ChatLift - Mental Health Companion")
st.write("I'm here to listen and help you feel better!")

# Important warning
st.error("**🚨 Crisis Help:** Contact 988 or text HOME to 741741. I'm not a replacement for professional help.")

# Initialize chat
if 'chat' not in st.session_state:
    st.session_state.chat = []
if 'last_input' not in st.session_state:
    st.session_state.last_input = ""

# Show conversation
for message in st.session_state.chat:
    st.write(message)

# Wellness suggestions
suggestions = {
    'stress': [
        "🧘 **Deep Breathing**: Inhale 4s, hold 4s, exhale 6s. Repeat 5 times.",
        "🎵 **Calm Music**: Listen to lo-fi or nature sounds for 10 mins.",
        "📝 **Journal**: Write down what's stressing you for 5 minutes.",
        "🚶 **Walk Break**: Take a 5-minute walk outside."
    ],
    'sad': [
        "🎶 **Uplifting Music**: Play your favorite happy song!",
        "📞 **Connect**: Text a friend just to say hi.",
        "🌞 **Sunlight**: Step outside for 5 minutes of fresh air.",
        "📺 **Comedy**: Watch a funny 5-minute video clip."
    ],
    'anxious': [
        "🌳 **Grounding**: Name 5 things you see, 4 you can touch, 3 you hear.",
        "💧 **Cool Down**: Splash cold water on your face.",
        "📦 **Box Breathing**: 4s in, 4s hold, 4s out, 4s hold.",
        "🎯 **Focus**: Do one small, simple task to regain control."
    ],
    'tired': [
        "😴 **Power Nap**: 20 minutes if possible.",
        "💧 **Hydrate**: Drink water + healthy snack.",
        "🚶 **Quick Walk**: 5 minutes outside to refresh.",
        "🎵 **Energy Music**: Listen to upbeat music for 5 mins."
    ],
    'lonely': [
        "📞 **Reach Out**: Call or text a family member.",
        "👥 **Community**: Join an online study group or forum.",
        "🐾 **Pet Therapy**: If you have a pet, spend time with them.",
        "🎨 **Creative**: Draw, write, or do something creative."
    ]
}

# User input with better handling
user_input = st.text_input("How are you feeling today?", key="user_input")

if user_input and user_input != st.session_state.last_input:
    st.session_state.last_input = user_input
    
    # Add user message
    st.session_state.chat.append(f"**You:** {user_input}")
    
    # Simple mood detection
    text = user_input.lower()
    
    # Crisis check
    if any(word in text for word in ['suicide', 'kill myself', 'end it all', 'harm myself']):
        response = "**ChatLift:** 🚨 **Please contact these resources immediately:**\n- **988** Suicide Prevention Lifeline\n- Text **HOME** to **741741**\n- **911** Emergency Services\n\nYou are not alone - professional help is available right now. 💙"
    
    # Mood-based responses
    elif any(word in text for word in ['stress', 'overwhelm', 'pressure', 'stressed']):
        tip = random.choice(suggestions['stress'])
        response = f"**ChatLift:** I hear you're feeling stressed. That's completely valid, especially for students. 💙\n\n**Try this remedy:** {tip}"
    
    elif any(word in text for word in ['sad', 'depress', 'down', 'unhappy', 'miserable']):
        tip = random.choice(suggestions['sad'])
        response = f"**ChatLift:** I'm sorry you're feeling down. Remember that feelings are temporary. 🌟\n\n**Try this remedy:** {tip}"
    
    elif any(word in text for word in ['anxious', 'worry', 'nervous', 'panic', 'anxiety']):
        tip = random.choice(suggestions['anxious'])
        response = f"**ChatLift:** Anxiety can feel overwhelming. Let's help calm your nervous system. 🤗\n\n**Try this remedy:** {tip}"
    
    elif any(word in text for word in ['tired', 'exhaust', 'fatigue', 'sleepy', 'burnout']):
        tip = random.choice(suggestions['tired'])
        response = f"**ChatLift:** When you're tired, everything feels harder. Let's boost your energy! ⚡\n\n**Try this remedy:** {tip}"
    
    elif any(word in text for word in ['lonely', 'alone', 'isolated', 'no friends']):
        tip = random.choice(suggestions['lonely'])
        response = f"**ChatLift:** Feeling lonely is really tough. Remember that connection is possible. 🤝\n\n**Try this remedy:** {tip}"
    
    elif any(word in text for word in ['low', 'empty', 'blah', 'meh']):
        tip = random.choice(suggestions['sad'] + suggestions['tired'])
        response = f"**ChatLift:** Those 'low' days can be really challenging. Be extra gentle with yourself today. 🌈\n\n**Try this remedy:** {tip}"
    
    else:
        general_tips = [
            "🧘 **Take 3 deep breaths** and notice how you feel",
            "💧 **Drink a glass of water** and stretch your body", 
            "🎵 **Listen to one song** that makes you feel good",
            "📝 **Write one sentence** about how you're feeling"
        ]
        tip = random.choice(general_tips)
        response = f"**ChatLift:** Thanks for sharing how you're feeling. Remember to be kind to yourself today. 🌟\n\n**Quick wellness tip:** {tip}"
    
    # Add bot response
    st.session_state.chat.append(response)
    
    # Force refresh
    st.rerun()

# Quick help buttons
st.write("---")
st.write("**💡 Quick Actions:**")

col1, col2, col3 = st.columns(3)
with col1:
    if st.button("😌 Breathing Guide"):
        st.info("**4-7-8 Breathing:** Inhale 4s, Hold 7s, Exhale 8s. Repeat 4 times.")
with col2:
    if st.button("🎵 Music Break"):
        st.info("**Try:** Calm piano, lo-fi beats, or nature sounds for 5 mins.")
with col3:
    if st.button("📝 Journal Prompt"):
        st.info("**Write:** 'Three things I'm grateful for today are...'")

if st.button("🆘 Crisis Resources"):
    st.error("""
    **Immediate Help Available:**
    - **988** Suicide Prevention Lifeline
    - **741741** Crisis Text Line  
    - **911** Emergency Services
    """)

if st.button("🔄 Clear Chat"):
    st.session_state.chat = []
    st.session_state.last_input = ""
    st.rerun()

# Instructions
st.write("---")
st.write("**💬 Try saying:** 'I'm stressed about exams', 'Feeling lonely', 'Really anxious today', 'So tired and overwhelmed'")
