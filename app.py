import streamlit as st
import random
from datetime import datetime

# Simple page setup
st.set_page_config(page_title="ChatLift", page_icon="🤗")

st.title("💬 ChatLift")
st.write("Your Mental Health Companion 🤗")

# Initialize chat
if 'messages' not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:
    if message["role"] == "user":
        st.markdown(f"**You:** {message['content']}")
    else:
        st.markdown(f"**ChatLift:** {message['content']}")

# Welcome message
if not st.session_state.messages:
    st.markdown("**ChatLift:** 🤗 Hello! I'm here to chat and support you. How are you feeling today?")

# User input
user_input = st.text_input("Type your message here...")

if user_input:
    # Add user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    
    # Simple responses
    text = user_input.lower()
    
    if any(word in text for word in ['stress', 'stressed', 'overwhelm']):
        response = "🧘 **I hear you're stressed!** Try deep breathing: Inhale 4s, hold 4s, exhale 6s 🌬️. You've got this! 💪"
    elif any(word in text for word in ['sad', 'down', 'depress']):
        response = "🎶 **I'm sorry you're feeling down.** Listen to your favorite happy song! 🎵 Music can help! 😊"
    elif any(word in text for word in ['anxious', 'worry', 'nervous']):
        response = "🌳 **Anxiety can be tough.** Name 3 things you can see around you 👀. Welcome to the present! 🌟"
    elif any(word in text for word in ['tired', 'exhaust', 'sleepy']):
        response = "😴 **Time for rest!** A quick 5-minute break or power nap can help 💤. You deserve it! 🌙"
    elif any(word in text for word in ['hi', 'hello', 'hey']):
        response = "🤗 **Hello!** Thanks for chatting with me! How are you feeling today? 🌈"
    else:
        response = "💭 **Thanks for sharing!** I'm here to listen. How are you feeling about that? ✨"
    
    # Add bot response
    st.session_state.messages.append({"role": "assistant", "content": response})
    
    # Refresh
    st.rerun()

# Clear chat
if st.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()
