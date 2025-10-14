import streamlit as st
import random
from datetime import datetime
import requests
from PIL import Image
from io import BytesIO

# Page setup
st.set_page_config(page_title="ChatLift", page_icon="🤗", layout="wide")

# Custom CSS for WhatsApp-like interface
st.markdown("""
<style>
    /* Main container */
    .main {
        background-color: #f0f0f0;
    }
    
    /* Chat messages */
    .user-message {
        background-color: #dcf8c6;
        padding: 10px 15px;
        border-radius: 10px 10px 0px 10px;
        margin: 5px 0;
        max-width: 70%;
        margin-left: auto;
        text-align: right;
        box-shadow: 0 1px 2px rgba(0,0,0,0.1);
    }
    
    .bot-message {
        background-color: white;
        padding: 10px 15px;
        border-radius: 10px 10px 10px 0px;
        margin: 5px 0;
        max-width: 70%;
        margin-right: auto;
        box-shadow: 0 1px 2px rgba(0,0,0,0.1);
    }
    
    /* Time stamp */
    .message-time {
        font-size: 0.7em;
        color: #999;
        margin-top: 5px;
    }
    
    /* Input area */
    .stTextInput>div>div>input {
        border-radius: 20px;
        padding: 12px 20px;
        border: 1px solid #ddd;
    }
    
    /* Header */
    .header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 15px;
        border-radius: 10px;
        text-align: center;
        margin-bottom: 20px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    
    .logo-container {
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 15px;
        margin-bottom: 10px;
    }
    
    .logo-title {
        font-size: 2.5em;
        font-weight: bold;
        margin: 0;
    }
    
    .logo-subtitle {
        font-size: 1.1em;
        opacity: 0.9;
        margin: 0;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'messages' not in st.session_state:
    st.session_state.messages = []
if 'conversation_started' not in st.session_state:
    st.session_state.conversation_started = False

# Header with your custom logo
st.markdown("""
<div class="header">
    <div class="logo-container">
        <div>
            <img src="https://i.ibb.co/4gTqQ4K1/logo.png" width="80" height="80" style="border-radius: 50%;">
        </div>
        <div>
            <div class="logo-title">ChatLift</div>
            <div class="logo-subtitle">Your Mental Health Companion</div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# Crisis warning
st.warning("**🚨 Crisis Help:** Contact 988 or text HOME to 741741. I'm not a replacement for professional help.")

# Chat container
chat_container = st.container()

# Display messages in WhatsApp style
with chat_container:
    # Welcome message if no conversation
    if not st.session_state.conversation_started and not st.session_state.messages:
        st.markdown(f"""
        <div class="bot-message">
            🤗 Hello! I'm ChatLift, your mental health companion. 
            I'm here to listen and support you anytime. 
            Feel free to share what's on your mind - you can talk about your feelings, 
            daily stress, or anything that's bothering you.
            <div class="message-time">{datetime.now().strftime("%H:%M")}</div>
        </div>
        """, unsafe_allow_html=True)
    
    # Display all messages
    for msg in st.session_state.messages:
        if msg["role"] == "user":
            st.markdown(f"""
            <div class="user-message">
                {msg["content"]}
                <div class="message-time">{msg["time"]}</div>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class="bot-message">
                {msg["content"]}
                <div class="message-time">{msg["time"]}</div>
            </div>
            """, unsafe_allow_html=True)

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

# User input at bottom
st.markdown("---")
user_input = st.text_input("Type a message...", key="user_input", placeholder="Share what's on your mind...")

if user_input:
    # Mark conversation as started
    st.session_state.conversation_started = True
    
    # Add user message
    st.session_state.messages.append({
        "role": "user", 
        "content": user_input,
        "time": datetime.now().strftime("%H:%M")
    })
    
    # Simple mood detection
    text = user_input.lower()
    
    # Crisis check
    if any(word in text for word in ['suicide', 'kill myself', 'end it all', 'harm myself']):
        response = "🚨 **Please contact these resources immediately:**\n\n• **988** Suicide Prevention Lifeline\n• Text **HOME** to **741741**\n• **911** Emergency Services\n\nYou are not alone - professional help is available right now. 💙"
    
    # Mood-based responses
    elif any(word in text for word in ['stress', 'overwhelm', 'pressure', 'stressed']):
        tip = random.choice(suggestions['stress'])
        response = f"I hear you're feeling stressed. That's completely valid. 💙\n\n**Try this:** {tip}"
    
    elif any(word in text for word in ['sad', 'depress', 'down', 'unhappy', 'miserable']):
        tip = random.choice(suggestions['sad'])
        response = f"I'm sorry you're feeling down. Remember that feelings are temporary. 🌟\n\n**Try this:** {tip}"
    
    elif any(word in text for word in ['anxious', 'worry', 'nervous', 'panic', 'anxiety']):
        tip = random.choice(suggestions['anxious'])
        response = f"Anxiety can feel overwhelming. Let's help calm your nervous system. 🤗\n\n**Try this:** {tip}"
    
    elif any(word in text for word in ['tired', 'exhaust', 'fatigue', 'sleepy', 'burnout']):
        tip = random.choice(suggestions['tired'])
        response = f"When you're tired, everything feels harder. Let's boost your energy! ⚡\n\n**Try this:** {tip}"
    
    elif any(word in text for word in ['lonely', 'alone', 'isolated', 'no friends']):
        tip = random.choice(suggestions['lonely'])
        response = f"Feeling lonely is really tough. Remember that connection is possible. 🤝\n\n**Try this:** {tip}"
    
    elif any(word in text for word in ['hi', 'hello', 'hey', 'hola']):
        response = "🤗 Hello! Thanks for reaching out. How are you feeling today? You can share anything that's on your mind."
    
    elif any(word in text for word in ['help', 'support', 'need help']):
        response = "I'm here to support you. Feel free to share what you're going through, and I'll suggest some helpful techniques. 💪"
    
    elif any(word in text for word in ['thank', 'thanks']):
        response = "You're welcome! I'm glad I could help. Remember I'm here anytime you need to talk. 🌟"
    
    else:
        # For any other message, respond supportively
        general_responses = [
            "Thanks for sharing that with me. How are you feeling about it?",
            "I appreciate you opening up. What's been on your mind lately?",
            "That sounds meaningful. How has that been affecting how you feel?",
            "Thank you for trusting me with that. How are you coping with everything?",
            "I'm here to listen. Tell me more about what you're experiencing.",
            "That sounds challenging. Would you like to talk more about it?"
        ]
        response = random.choice(general_responses)
    
    # Add bot response
    st.session_state.messages.append({
        "role": "assistant", 
        "content": response,
        "time": datetime.now().strftime("%H:%M")
    })
    
    # Refresh to show new messages
    st.rerun()

# Quick actions in sidebar
with st.sidebar:
    st.markdown("### 💡 Quick Help")
    
    if st.button("😌 Breathing Exercise"):
        st.info("**4-7-8 Breathing:** Inhale 4s, Hold 7s, Exhale 8s. Repeat 4 times.")
    
    if st.button("🎵 Music Break"):
        st.info("**Try:** Calm piano, lo-fi beats, or nature sounds for 5 mins.")
    
    if st.button("📝 Journal Prompt"):
        st.info("**Write:** 'Three things I'm grateful for today are...'")
    
    if st.button("🆘 Crisis Help"):
        st.error("""
        **Immediate Help:**
        - **988** Suicide Prevention
        - **741741** Crisis Text Line  
        - **911** Emergency
        """)
    
    if st.button("🔄 Clear Chat"):
        st.session_state.messages = []
        st.session_state.conversation_started = False
        st.rerun()

# Instructions
st.sidebar.markdown("---")
st.sidebar.markdown("**💬 You can talk about:**")
st.sidebar.markdown("- Your feelings 😊😢😴")
st.sidebar.markdown("- Daily stress 📚")
st.sidebar.markdown("- Relationships 💑")
st.sidebar.markdown("- Anything on your mind 💭")

# Footer
st.sidebar.markdown("---")
st.sidebar.markdown("**ChatLift** 🤗")
st.sidebar.markdown("*Lifting your mood, one chat at a time*")
