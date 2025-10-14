import streamlit as st
import random
from datetime import datetime

# Page setup - SIMPLE VERSION
st.set_page_config(page_title="ChatLift", page_icon="🤗", layout="centered")

# SIMPLE CSS that works
st.markdown("""
<style>
    .user-message {
        background-color: #dcf8c6;
        padding: 10px 15px;
        border-radius: 15px 15px 0px 15px;
        margin: 8px 0;
        margin-left: auto;
        margin-right: 0;
        max-width: 80%;
    }
    
    .bot-message {
        background-color: white;
        padding: 10px 15px;
        border-radius: 15px 15px 15px 0px;
        margin: 8px 0;
        margin-right: auto;
        margin-left: 0;
        max-width: 80%;
        border: 1px solid #e0e0e0;
    }
    
    .message-time {
        font-size: 0.7em;
        color: #666;
        margin-top: 5px;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'messages' not in st.session_state:
    st.session_state.messages = []
if 'chat_mode' not in st.session_state:
    st.session_state.chat_mode = "Chat with Bot"

# Header
st.markdown("<h1 style='text-align: center; color: #25d366;'>💬 ChatLift</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; font-size: 18px;'>Your Mental Health Companion 🤗</p>", unsafe_allow_html=True)

# Mode selection
col1, col2 = st.columns(2)
with col1:
    if st.button("💬 Chat Mode", use_container_width=True):
        st.session_state.chat_mode = "Chat with Bot"
        st.session_state.messages = []
        st.rerun()

with col2:
    if st.button("📊 Mood Analysis", use_container_width=True):
        st.session_state.chat_mode = "Mood Analysis"
        st.session_state.messages = []
        st.rerun()

st.write(f"**Current Mode:** 🟢 **{st.session_state.chat_mode}**")

# Display chat
for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.markdown(f"""
        <div class="user-message">
            {msg["content"]}
            <div class="message-time" style='text-align: right;'>{msg["time"]}</div>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown(f"""
        <div class="bot-message">
            {msg["content"]}
            <div class="message-time" style='text-align: left;'>{msg["time"]}</div>
        </div>
        """, unsafe_allow_html=True)

# Welcome message if empty
if not st.session_state.messages:
    if st.session_state.chat_mode == "Chat with Bot":
        welcome = "🤗 **Hello!** I'm ChatLift! I'm here to chat with you about anything - your day, feelings, or whatever's on your mind! 🌟 What would you like to share?"
    else:
        welcome = "📊 **Mood Analysis Mode!** Tell me how you're feeling and I'll suggest helpful remedies! 🌈 How are you feeling right now?"
    
    st.markdown(f"""
    <div class="bot-message">
        {welcome}
        <div class="message-time" style='text-align: left;'>{datetime.now().strftime("%H:%M")}</div>
    </div>
    """, unsafe_allow_html=True)

# User input
st.markdown("---")
user_input = st.text_input("💭 Type your message here...", key="user_input")

# Response logic
suggestions = {
    'stress': "🧘 **Try this:** Deep breathing - Inhale 4s, hold 4s, exhale 6s 🌬️. Repeat 5 times! You've got this! 💪",
    'sad': "🎶 **Try this:** Listen to your favorite happy song! 🎵 Music can instantly lift your mood! 😊",
    'anxious': "🌳 **Try this:** Name 3 things you can see around you 👀. Welcome back to the present moment! 🌟",
    'tired': "😴 **Try this:** A quick 5-minute rest or power nap 💤. You deserve some rest! 🌙",
    'lonely': "💕 **Try this:** Reach out to someone you care about 📱. Connection is healing! 🤗"
}

if user_input:
    # Add user message
    st.session_state.messages.append({
        "role": "user", 
        "content": user_input,
        "time": datetime.now().strftime("%H:%M")
    })
    
    text = user_input.lower()
    
    if st.session_state.chat_mode == "Chat with Bot":
        # Chat mode responses
        if any(word in text for word in ['hi', 'hello', 'hey']):
            response = "🤗 **Hello there!** So nice to chat with you! 🌟 How's your day going? 💫"
        elif any(word in text for word in ['thank', 'thanks']):
            response = "💖 **You're welcome!** I'm always here for you! 🌈 You're doing amazing! 🎉"
        else:
            chat_responses = [
                "💭 **Thanks for sharing!** Tell me more about that! 🌟 I'm listening! 🤗",
                "🌈 **That's interesting!** How does that make you feel? 💫",
                "✨ **I appreciate you opening up!** What's on your mind? 🌸"
            ]
            response = random.choice(chat_responses)
    
    else:  # Mood Analysis mode
        if any(word in text for word in ['stress', 'overwhelm']):
            response = f"📊 **I sense some stress** 💼\n\nThat's completely understandable! 🌟\n\n{suggestions['stress']}"
        elif any(word in text for word in ['sad', 'down', 'depress']):
            response = f"📊 **I sense some sadness** 💔\n\nYour feelings are valid! 🌈\n\n{suggestions['sad']}"
        elif any(word in text for word in ['anxious', 'worry', 'nervous']):
            response = f"📊 **I sense some anxiety** 🌪️\n\nLet's help calm your mind! 🕊️\n\n{suggestions['anxious']}"
        elif any(word in text for word in ['tired', 'exhaust', 'sleepy']):
            response = f"📊 **I sense some tiredness** 😴\n\nTime for some self-care! 💖\n\n{suggestions['tired']}"
        elif any(word in text for word in ['lonely', 'alone']):
            response = f"📊 **I sense some loneliness** 🌙\n\nYou're not alone! 🤝\n\n{suggestions['lonely']}"
        else:
            response = "📊 **Thanks for sharing!** 🌟\n\n**Quick tip:** Take 3 deep breaths and drink some water! 💧 You're doing great! 🎉"
    
    # Add bot response
    st.session_state.messages.append({
        "role": "assistant", 
        "content": response,
        "time": datetime.now().strftime("%H:%M")
    })
    
    st.rerun()

# Quick actions
st.markdown("---")
st.markdown("### 💡 Quick Actions")

col1, col2 = st.columns(2)
with col1:
    if st.button("😌 Breathing"):
        st.info("**4-7-8 Breathing:** Inhale 4s, Hold 7s, Exhale 8s 🌬️")
with col2:
    if st.button("🎵 Music"):
        st.info("**Music break:** Lo-fi or nature sounds 🎶")

col3, col4 = st.columns(2)
with col3:
    if st.button("📝 Journal"):
        st.info("**Write:** 'Three things I'm grateful for' ✍️")
with col4:
    if st.button("🔄 Clear"):
        st.session_state.messages = []
        st.rerun()
