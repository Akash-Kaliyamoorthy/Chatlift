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

# Show conversation
for message in st.session_state.chat:
    st.write(message)

# User input
user_input = st.text_input("How are you feeling today?")

# Wellness suggestions
suggestions = {
    'stress': [
        "🧘 **Deep Breathing**: Inhale 4s, hold 4s, exhale 6s. Repeat 5 times.",
        "🎵 **Calm Music**: Listen to lo-fi or nature sounds for 10 mins.",
        "📝 **Journal**: Write down what's stressing you for 5 minutes."
    ],
    'sad': [
        "🎶 **Uplifting Music**: Play your favorite happy song!",
        "📞 **Connect**: Text a friend just to say hi.",
        "🌞 **Sunlight**: Step outside for 5 minutes of fresh air."
    ],
    'anxious': [
        "🌳 **Grounding**: Name 5 things you see, 4 you can touch, 3 you hear.",
        "💧 **Cool Down**: Splash cold water on your face.",
        "📦 **Box Breathing**: 4s in, 4s hold, 4s out, 4s hold."
    ],
    'tired': [
        "😴 **Power Nap**: 20 minutes if possible.",
        "💧 **Hydrate**: Drink water + healthy snack.",
        "🚶 **Quick Walk**: 5 minutes outside to refresh."
    ]
}

if user_input:
    # Add user message
    st.session_state.chat.append(f"**You:** {user_input}")
    
    # Simple mood detection
    text = user_input.lower()
    
    # Crisis check
    if any(word in text for word in ['suicide', 'kill myself', 'end it all', 'harm myself']):
        response = "**ChatLift:** 🚨 **Please contact these resources immediately:**\n- **988** Suicide Prevention Lifeline\n- Text **HOME** to **741741**\n- **911** Emergency Services\nYou are not alone - professional help is available right now."
    
    # Mood-based responses
    elif 'stress' in text or 'overwhelm' in text:
        tip = random.choice(suggestions['stress'])
        response = f"**ChatLift:** I hear you're feeling stressed. That's completely valid. 💙\n\n**Try this:** {tip}"
    
    elif 'sad' in text or 'depress' in text or 'down' in text:
        tip = random.choice(suggestions['sad'])
        response = f"**ChatLift:** I'm sorry you're feeling down. Remember this will pass. 🌟\n\n**Try this:** {tip}"
    
    elif 'anxious' in text or 'worry' in text or 'nervous' in text:
        tip = random.choice(suggestions['anxious'])
        response = f"**ChatLift:** Anxiety can feel overwhelming. Let's ground yourself. 🤗\n\n**Try this:** {tip}"
    
    elif 'tired' in text or 'exhaust' in text or 'fatigue' in text:
        tip = random.choice(suggestions['tired'])
        response = f"**ChatLift:** When you're tired, everything feels harder. Let's boost your energy! ⚡\n\n**Try this:** {tip}"
    
    else:
        response = "**ChatLift:** Thanks for sharing. Be kind to yourself today. 🌈\n\n**Quick tip:** Take 3 deep breaths and drink some water!"
    
    # Add bot response
    st.session_state.chat.append(response)
    
    # Refresh to show new messages
    st.rerun()

# Quick help buttons
st.write("---")
st.write("**Quick Actions:**")

if st.button("😌 Breathing Exercise"):
    st.info("**4-7-8 Breathing:** Inhale 4s, Hold 7s, Exhale 8s. Repeat 4 times.")

if st.button("🎵 Music Break"):
    st.info("**Try:** Calm piano, lo-fi beats, or nature sounds for 5 mins.")

if st.button("📝 Journal Prompt"):
    st.info("**Write:** 'Three things I'm grateful for today are...'")

if st.button("🔄 Clear Chat"):
    st.session_state.chat = []
    st.rerun()
