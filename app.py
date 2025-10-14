import streamlit as st
import random
from datetime import datetime

# Page setup
st.set_page_config(page_title="ChatLift", page_icon="🤗", layout="wide")

# WhatsApp-style CSS with BLACK TEXT
st.markdown("""
<style>
    /* Main container */
    .main .block-container {
        padding-top: 2rem;
    }
    
    /* User messages - RIGHT side */
    .user-message {
        background-color: #dcf8c6;
        padding: 12px 16px;
        border-radius: 15px 15px 0px 15px;
        margin: 10px 0;
        margin-left: 30%;
        max-width: 70%;
        border: 1px solid #e0e0e0;
        box-shadow: 0 1px 2px rgba(0,0,0,0.1);
        color: black;
    }
    
    /* Bot messages - LEFT side */
    .bot-message {
        background-color: white;
        padding: 12px 16px;
        border-radius: 15px 15px 15px 0px;
        margin: 10px 0;
        margin-right: 30%;
        max-width: 70%;
        border: 1px solid #e0e0e0;
        box-shadow: 0 1px 2px rgba(0,0,0,0.1);
        color: black;
    }
    
    /* Time stamp */
    .message-time {
        font-size: 0.7em;
        color: #666;
        margin-top: 5px;
    }
    
    /* Sidebar styling */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #128c7e 0%, #075e54 100%);
    }
    
    [data-testid="stSidebar"] .stButton button {
        background: white;
        color: #075e54;
        border: none;
        border-radius: 10px;
        padding: 10px;
        margin: 5px 0;
        width: 100%;
        font-weight: bold;
    }
    
    [data-testid="stSidebar"] .stButton button:hover {
        background: #25d366;
        color: white;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'messages' not in st.session_state:
    st.session_state.messages = []
if 'last_input' not in st.session_state:
    st.session_state.last_input = ""
if 'chat_mode' not in st.session_state:
    st.session_state.chat_mode = "💬 Chat with Bot"

# SIDEBAR - Quick Actions
with st.sidebar:
    st.markdown("<h2 style='color: white; text-align: center;'>🚀 Quick Actions</h2>", unsafe_allow_html=True)
    
    # Mode selection
    st.markdown("<p style='color: white;'>🎯 <b>Choose Mode:</b></p>", unsafe_allow_html=True)
    
    if st.button("💬 Friendly Chat", use_container_width=True):
        st.session_state.chat_mode = "💬 Chat with Bot"
        st.session_state.messages = []
        st.session_state.last_input = ""
        st.rerun()
    
    if st.button("📊 Mood Analysis", use_container_width=True):
        st.session_state.chat_mode = "📊 Mood Analysis"
        st.session_state.messages = []
        st.session_state.last_input = ""
        st.rerun()
    
    st.markdown("---")
    
    # Wellness tools
    st.markdown("<p style='color: white;'>🧘 <b>Wellness Tools:</b></p>", unsafe_allow_html=True)
    
    if st.button("😌 Breathing Exercise", use_container_width=True):
        st.info("**4-7-8 Breathing:** 🌬️\nInhale 4s, Hold 7s, Exhale 8s\nRepeat 4 times for instant calm! 🕊️")
    
    if st.button("🎵 Music Therapy", use_container_width=True):
        st.info("**Soulful Sounds:** 🎶\nTry: Calm piano 🎹 or nature sounds 🌊 for 5 mins of bliss! 💫")
    
    if st.button("📝 Journal Prompt", use_container_width=True):
        st.info("**Heart Writing:** ✍️\n'Three things I'm grateful for today...' 🌈")
    
    if st.button("🌞 Positive Boost", use_container_width=True):
        affirmations = [
            "🌟 **You are enough, just as you are!** 💫",
            "🌈 **This feeling is temporary!** ✨", 
            "💖 **You're doing better than you think!** 🎉"
        ]
        st.success(random.choice(affirmations))
    
    st.markdown("---")
    
    if st.button("🗑️ Clear Chat History", use_container_width=True):
        st.session_state.messages = []
        st.session_state.last_input = ""
        st.rerun()
    
    # Footer
    st.markdown("<p style='color: white; text-align: center;'>💬<br><b>ChatLift</b><br><i>Your mental wellness companion</i></p>", unsafe_allow_html=True)

# MAIN CONTENT AREA
st.markdown("<h1 style='text-align: center; color: #128c7e;'>💬 ChatLift</h1>", unsafe_allow_html=True)
st.markdown(f"<p style='text-align: center; font-size: 18px;'>🤗 Your Mental Health Companion | <b>Mode: {st.session_state.chat_mode}</b></p>", unsafe_allow_html=True)

# Display chat messages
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

# Welcome message
if not st.session_state.messages:
    if st.session_state.chat_mode == "💬 Chat with Bot":
        welcome_msg = "🤗 **Hello lovely human!** I'm ChatLift, your friendly mental wellness companion! 🌟\n\nI'm here to chat with you about anything - your day, dreams, feelings, or whatever's on your mind! 💫\n\nWhat would you like to talk about today? ✨"
    else:
        welcome_msg = "📊 **Welcome to Mood Analysis!** 🎭\n\nTell me how you're feeling and I'll suggest perfect remedies to lift your spirits! 🌈\n\nHow are you feeling right now? 💭"
    
    st.markdown(f"""
    <div class="bot-message">
        {welcome_msg}
        <div class="message-time" style='text-align: left;'>{datetime.now().strftime("%H:%M")}</div>
    </div>
    """, unsafe_allow_html=True)

# User input
st.markdown("---")
user_input = st.text_input("💭 Type your message here...", key="user_input", placeholder="Share what's on your mind...")

# Response system - FIXED VERSION
if user_input and user_input != st.session_state.last_input:
    st.session_state.last_input = user_input
    
    # Add user message
    st.session_state.messages.append({
        "role": "user", 
        "content": user_input,
        "time": datetime.now().strftime("%H:%M")
    })
    
    text = user_input.lower()
    
    # CHAT MODE responses - IMPROVED!
    if st.session_state.chat_mode == "💬 Chat with Bot":
        if any(word in text for word in ['hi', 'hello', 'hey']):
            responses = [
                "🤗 **Hello there!** So wonderful to chat with you! 🌟 How's your day going? 💫",
                "👋 **Hey amazing human!** Thanks for stopping by! 🌈 What's on your mind today? ✨",
                "💖 **Welcome back!** I'm so happy you're here! 🎉 How are you feeling? 🌸"
            ]
            response = random.choice(responses)
        
        elif any(word in text for word in ['stress', 'stressed', 'overwhelm', 'pressure']):
            responses = [
                "😔 **I hear that stress loud and clear.** Exam pressure can feel overwhelming, but remember - this is temporary! 🌟 Would you like to try a quick breathing exercise? 🧘",
                "💼 **That sounds really tough.** Academic stress is completely valid! 🌈 How about we break this down together? You're stronger than you think! 💪",
                "🌪️ **I feel the weight in your words.** Stress can make everything feel heavier. 🌟 Remember to be kind to yourself - you're doing your best! 🌸"
            ]
            response = random.choice(responses)
        
        elif any(word in text for word in ['bad', 'worst', 'terrible', 'awful', 'horrible']):
            responses = [
                "💔 **I'm really sorry you're going through this.** Those 'worst' feelings can be so heavy. 🌟 I'm here with you - you don't have to carry it alone. 🤗",
                "🌧️ **That sounds incredibly difficult.** When everything feels 'worst,' remember that feelings are visitors, not permanent residents. 🌈 I'm listening. 💫",
                "🫂 **My heart goes out to you.** Those dark moments can feel endless, but dawn always follows night. 🌅 I'm here to sit with you in this. 💖"
            ]
            response = random.choice(responses)
        
        elif any(word in text for word in ['sad', 'depress', 'down', 'unhappy', 'miserable']):
            responses = [
                "🌧️ **I'm holding space for your sadness.** It takes courage to share these feelings. 🌟 However dark it feels now, light will find its way back. ✨",
                "💙 **Your sadness is valid and heard.** Sometimes the heart needs to feel heavy before it can feel light again. 🌈 I'm here with you. 🤗",
                "🌸 **Thank you for trusting me with your feelings.** Sadness can feel lonely, but you're not alone in this. 💫 I'm right here with you. 💖"
            ]
            response = random.choice(responses)
        
        elif any(word in text for word in ['anxious', 'worry', 'nervous', 'panic', 'anxiety']):
            responses = [
                "🌪️ **I sense the anxiety swirling.** That fight-or-flight feeling is so real. 🌟 Let's breathe through this together - you're safe here. 🕊️",
                "🌀 **Anxiety can make everything feel so urgent.** Remember: This moment will pass. 🌈 You have everything within you to find calm. 💫",
                "🛡️ **I hear the worry in your words.** Your mind is trying to protect you, but you're actually safe right now. 🌟 Let's ground ourselves together. 🌸"
            ]
            response = random.choice(responses)
        
        elif any(word in text for word in ['tired', 'exhaust', 'fatigue', 'sleepy', 'burnout']):
            responses = [
                "😴 **Your body and mind are asking for rest.** That exhaustion is real and valid. 🌟 How about we honor that need together? 💤",
                "⚡ **I hear that tiredness deep in my bones.** Burnout is your system saying 'enough.' 🌈 You deserve gentle care and rest. 🌸",
                "🌙 **That fatigue sounds overwhelming.** Remember that rest isn't lazy - it's essential fuel. 💫 Your worth isn't measured by productivity. 💖"
            ]
            response = random.choice(responses)
        
        elif any(word in text for word in ['thank', 'thanks']):
            responses = [
                "💫 **You're most welcome!** It's my absolute pleasure to be here for you! 🌟",
                "🌈 **Aww, thank YOU!** Your trust means the world to me! ✨",
                "🌸 **The honor is all mine!** So grateful I can support you! 💖"
            ]
            response = random.choice(responses)
        
        else:
            # Better general responses
            chat_responses = [
                "💭 **Thank you for sharing that with me.** How is that sitting with you right now? 🌟",
                "🌈 **I appreciate you opening up.** What's the heart of what you're feeling? 💫",
                "✨ **That sounds meaningful.** How has this been living in your body and mind? 🌸",
                "🤗 **I'm here with you in this.** Would you like to explore this feeling more together? 💖",
                "🎯 **Thanks for trusting me with that.** What would feel supportive right now? 🌟"
            ]
            response = random.choice(chat_responses)
    
    # MOOD ANALYSIS mode - SAME AS BEFORE
    else:
        if any(word in text for word in ['stress', 'overwhelm', 'pressure']):
            remedies = [
                "🧘 **Deep Breathing:** Inhale 4s, hold 4s, exhale 6s 🌬️. Repeat 5 times! ✨",
                "🎵 **Calm Music:** Listen to lo-fi beats for 10 mins 🎶. Let the stress melt away! 🌊",
                "📝 **Journal Release:** Write down your stresses for 5 mins ✍️. Watch them become manageable! 🌈"
            ]
            response = f"📊 **I sense some stress** 💼\n\nThat's completely understandable! 🌟\n\n**✨ Your Remedy:**\n{random.choice(remedies)}\n\nYou've got this! 💪"
        
        elif any(word in text for word in ['sad', 'down', 'depress', 'unhappy']):
            remedies = [
                "🎶 **Happy Tunes:** Play your favorite uplifting song! 🎵 Instant mood boost! 😊",
                "💕 **Connection:** Text a friend just to say hi! 💬 Feel the warmth! 🤗",
                "🌞 **Sunshine Break:** Step outside for 5 mins ☀️. Nature's healing power! 🌸"
            ]
            response = f"📊 **I sense some sadness** 💔\n\nYour feelings are valid and temporary! 🌈\n\n**✨ Your Remedy:**\n{random.choice(remedies)}\n\nBrighter days are coming! 🌞"
        
        elif any(word in text for word in ['anxious', 'worry', 'nervous', 'anxiety']):
            remedies = [
                "🌍 **Grounding:** Name 5 things you see 👀, 4 you can touch ✋. Welcome back! 🌟",
                "💧 **Cool Reset:** Splash cold water on your face 💦. Instant refresh! ⚡",
                "📦 **Box Breathing:** Breathe in 4s ⏱️, hold 4s 🤐, out 4s 🎈. Find peace! 🕊️"
            ]
            response = f"📊 **I sense some anxiety** 🌪️\n\nLet's gently calm those waves! 🌊\n\n**✨ Your Remedy:**\n{random.choice(remedies)}\n\nYou are safe in this moment! 🛡️"
        
        elif any(word in text for word in ['tired', 'exhaust', 'fatigue', 'sleepy']):
            remedies = [
                "😴 **Power Rest:** 20-minute nap if possible 💤. Wake up refreshed! 🌅",
                "💧 **Energy Boost:** Water + healthy snack 🍎. Fuel your body! 🔋",
                "🚶 **Revitalizing Walk:** 5 mins outside 🌤️. New energy awaits! 🎉"
            ]
            response = f"📊 **I sense some tiredness** 😴\n\nTime for gentle self-care! 💖\n\n**✨ Your Remedy:**\n{random.choice(remedies)}\n\nRest is self-love! 🌟"
        
        else:
            remedies = [
                "🧘 **Mindful Moment:** Take 3 deep breaths 🌬️. You're exactly where you need to be! 🌟",
                "💧 **Hydration Hug:** Drink water and stretch 🚰. Small acts, big changes! ✨",
                "🎵 **Soul Song:** Listen to one happy song 🎶. Instant soul medicine! 💖"
            ]
            response = f"📊 **Thanks for sharing!** 🌟\n\nEvery emotion is valid! 🌈\n\n**✨ Quick Wellness Boost:**\n{random.choice(remedies)}\n\nYou're doing great! 🎉"
    
    # Add bot response
    st.session_state.messages.append({
        "role": "assistant", 
        "content": response,
        "time": datetime.now().strftime("%H:%M")
    })
    
    st.rerun()

# Conversation tips
st.markdown("---")
st.markdown("**💬 Try saying:** 'I'm stressed about exams' • 'Feeling lonely today' • 'Really anxious' • 'So tired'")
