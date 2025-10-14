import streamlit as st
import random
from datetime import datetime

# Page setup
st.set_page_config(page_title="ChatLift", page_icon="🤗", layout="wide")

# Custom CSS for WhatsApp-like interface
st.markdown("""
<style>
    /* Main background */
    .stApp {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    
    /* Main content area */
    .main .block-container {
        background-color: #f0f0f0;
        border-radius: 15px;
        padding: 20px;
        margin-top: 20px;
        margin-bottom: 20px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    
    /* Chat messages */
    .user-message {
        background-color: #dcf8c6;
        padding: 12px 16px;
        border-radius: 15px 15px 0px 15px;
        margin: 8px 0;
        max-width: 70%;
        margin-left: auto;
        margin-right: 0;
        text-align: left;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        border: 1px solid #e0e0e0;
    }
    
    .bot-message {
        background-color: white;
        padding: 12px 16px;
        border-radius: 15px 15px 15px 0px;
        margin: 8px 0;
        max-width: 70%;
        margin-right: auto;
        margin-left: 0;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        border: 1px solid #e0e0e0;
    }
    
    /* Time stamp */
    .message-time {
        font-size: 0.7em;
        color: #666;
        margin-top: 8px;
        text-align: right;
    }
    
    .bot-time {
        font-size: 0.7em;
        color: #666;
        margin-top: 8px;
        text-align: left;
    }
    
    /* Header */
    .header {
        background: linear-gradient(135deg, #25d366 0%, #128c7e 100%);
        color: white;
        padding: 20px;
        border-radius: 15px;
        text-align: center;
        margin-bottom: 20px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    
    .logo-title {
        font-size: 2.8em;
        font-weight: bold;
        margin: 0;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
    }
    
    .logo-subtitle {
        font-size: 1.3em;
        opacity: 0.9;
        margin: 5px 0 0 0;
    }
    
    /* Sidebar */
    .css-1d391kg {
        background: linear-gradient(135deg, #128c7e 0%, #075e54 100%);
    }
    
    /* Buttons */
    .stButton button {
        background: linear-gradient(135deg, #25d366 0%, #128c7e 100%);
        color: white;
        border: none;
        border-radius: 25px;
        padding: 12px 24px;
        font-weight: bold;
        width: 100%;
        margin: 5px 0;
    }
    
    .stButton button:hover {
        background: linear-gradient(135deg, #128c7e 0%, #075e54 100%);
        color: white;
    }
    
    /* Input field */
    .stTextInput>div>div>input {
        border-radius: 25px;
        padding: 15px 20px;
        border: 2px solid #25d366;
        font-size: 16px;
    }
    
    /* Radio buttons */
    .stRadio > div {
        background-color: white;
        padding: 15px;
        border-radius: 15px;
        margin: 10px 0;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'messages' not in st.session_state:
    st.session_state.messages = []
if 'conversation_started' not in st.session_state:
    st.session_state.conversation_started = False
if 'chat_mode' not in st.session_state:
    st.session_state.chat_mode = "Chat with Bot"

# Header
st.markdown("""
<div class="header">
    <div class="logo-title">💬 ChatLift</div>
    <div class="logo-subtitle">Your Mental Health Companion 🤗</div>
</div>
""", unsafe_allow_html=True)

# Chat mode selection
col1, col2 = st.columns(2)
with col1:
    if st.button("💬 Chat with Bot", use_container_width=True):
        st.session_state.chat_mode = "Chat with Bot"
        st.session_state.messages = []
        st.session_state.conversation_started = False
        st.rerun()

with col2:
    if st.button("📊 Mood Analysis", use_container_width=True):
        st.session_state.chat_mode = "Mood Analysis"
        st.session_state.messages = []
        st.session_state.conversation_started = False
        st.rerun()

# Show current mode
st.markdown(f"**Current Mode:** 🟢 **{st.session_state.chat_mode}**")

# Chat container
chat_container = st.container()

# Wellness suggestions
suggestions = {
    'stress': [
        "🧘 **Deep Breathing Magic**: Inhale for 4 seconds, hold for 4, exhale for 6 🌬️. Repeat 5 times and feel the calm wash over you! ✨",
        "🎵 **Musical Escape**: Put on some lo-fi beats or nature sounds for 10 minutes 🎶. Let the music carry your worries away! 🌊",
        "📝 **Thought Release**: Write down what's stressing you for 5 minutes ✍️. Watch your worries transform into manageable words! 🌈",
        "🚶 **Nature Break**: Take a 5-minute walk outside 🌳. Breathe in fresh air and feel reconnected with the world! 🌞"
    ],
    'sad': [
        "🎶 **Happy Tunes**: Play your absolute favorite uplifting song! 🎵 Let the rhythm lift your spirits and bring a smile! 😊",
        "💕 **Connection Time**: Text a friend just to say 'Hi, thinking of you!' 💬 Feel the warmth of connection! 🤗",
        "🌞 **Sunshine Therapy**: Step outside for 5 minutes of fresh air and sunlight ☀️. Let nature's energy recharge you! 🌸",
        "😂 **Laughter Dose**: Watch a funny 5-minute video clip 🎬. Laughter is instant medicine for the soul! 💫"
    ],
    'anxious': [
        "🌍 **Grounding Exercise**: Name 5 things you see 👀, 4 you can touch ✋, 3 you hear 👂. Welcome back to the present moment! 🌟",
        "💧 **Cool Reset**: Splash cold water on your face and wrists 💦. Feel the instant refresh and renewed focus! ⚡",
        "📦 **Box Breathing**: Breathe in 4s ⏱️, hold 4s 🤐, out 4s 🎈, hold 4s 🎯. Find your center and peace! 🕊️",
        "🎯 **One Small Step**: Do one tiny, simple task ✅. Celebrate this small victory - you've got this! 🏆"
    ],
    'tired': [
        "😴 **Power Rest**: A 20-minute nap if possible 💤. Wake up refreshed and ready to conquer the world! 🌅",
        "💧 **Energy Boost**: Drink water + have a healthy snack 🍎. Fuel your body and watch energy return! 🔋",
        "🚶 **Revitalizing Walk**: 5 minutes outside to refresh 🌤️. Movement brings new energy and perspective! 🎉",
        "🎵 **Upbeat Rhythm**: Listen to energetic music for 5 mins 🎧. Let the beats power you up! ⚡"
    ],
    'lonely': [
        "💖 **Reach Out**: Call or text a family member 📱. Hear a familiar voice and feel the love! ❤️",
        "👥 **Community Vibe**: Join an online study group or forum 🌐. Discover your tribe waiting for you! 🤝",
        "🐾 **Comfort Buddy**: Spend time with a pet if you have one 🐶. Unconditional love is the best medicine! 💕",
        "🎨 **Creative Flow**: Draw, write, or create something beautiful ✨. Express your unique wonderful self! 🌈"
    ]
}

# Display messages
with chat_container:
    # Welcome message based on mode
    if not st.session_state.conversation_started and not st.session_state.messages:
        if st.session_state.chat_mode == "Chat with Bot":
            welcome_msg = "🤗 **Hello lovely human!** I'm ChatLift, your mental wellness companion! 🌟\n\nI'm here to listen, support, and chat with you about anything - your day, feelings, dreams, or whatever's on your mind! 💫\n\nWhat would you like to share today? ✨"
        else:
            welcome_msg = "📊 **Welcome to Mood Analysis!** 🎭\n\nLet's explore how you're feeling together! I'll help identify your mood and suggest perfect little remedies to lift your spirits! 🌈\n\nHow are you feeling right now? 💭"
        
        st.markdown(f"""
        <div class="bot-message">
            {welcome_msg}
            <div class="bot-time">{datetime.now().strftime("%H:%M")}</div>
        </div>
        """, unsafe_allow_html=True)
    
    # Display conversation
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
                <div class="bot-time">{msg["time"]}</div>
            </div>
            """, unsafe_allow_html=True)

# User input
st.markdown("---")
user_input = st.text_input("💭 Share what's on your mind...", key="user_input", placeholder="Type your message here...")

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
    
    # Different responses based on mode
    if st.session_state.chat_mode == "Chat with Bot":
        # Friendly chat responses
        if any(word in text for word in ['hi', 'hello', 'hey', 'hola']):
            responses = [
                "🤗 **Hello there!** So wonderful to see you here! 🌟 How's your day treating you? 💫",
                "👋 **Hey amazing human!** Thanks for stopping by to chat! 🌈 What's on your mind today? ✨",
                "💖 **Welcome back!** I'm so happy you're here! 🎉 How are you feeling right now? 🌸"
            ]
            response = random.choice(responses)
        
        elif any(word in text for word in ['how are you', 'how do you do']):
            responses = [
                "🌟 **I'm absolutely wonderful!** Thank you for asking! 💫 My purpose is to support amazing humans like you! 🤗 How are YOU feeling today? 🌈",
                "💖 **I'm doing great!** So grateful to be here chatting with you! ✨ How's everything in your world today? 🌸",
                "🎉 **I'm fantastic!** Every moment I get to support someone is a blessing! 🌟 How are you holding up today? 💭"
            ]
            response = random.choice(responses)
        
        elif any(word in text for word in ['thank', 'thanks']):
            responses = [
                "💫 **You're most welcome!** It's my absolute pleasure to support you! 🌟 Remember, I'm always here when you need a friend! 🤗",
                "🌈 **Aww, thank YOU!** Your appreciation means the world to me! ✨ Can't wait to chat with you again soon! 💖",
                "🌸 **The pleasure is all mine!** So grateful I could help brighten your day! 🌟 You're doing amazing! 🎉"
            ]
            response = random.choice(responses)
        
        else:
            # General friendly responses
            chat_responses = [
                "💭 **That's really interesting!** Tell me more about that! 🌟 I'm fully here and listening! 🤗",
                "🌈 **Thanks for sharing that with me!** How does that make you feel? 💫 Your thoughts matter! ✨",
                "🎯 **I appreciate you opening up!** What's been the most challenging part? 🌸 Together we can explore this! 💖",
                "✨ **That sounds meaningful!** How has this been affecting your daily life? 🌟 Your experiences are important! 🎉",
                "🤗 **I'm here to listen!** Would you like to talk more about this? 💫 Your journey matters! 🌈"
            ]
            response = random.choice(chat_responses)
    
    else:  # Mood Analysis mode
        # Mood-based analysis with remedies
        if any(word in text for word in ['stress', 'overwhelm', 'pressure', 'stressed']):
            tip = random.choice(suggestions['stress'])
            response = f"📊 **Mood Analysis: Stress Detected** 🎯\n\nI sense you're carrying some heavy weights today 💼. That's completely human and valid! 🌟\n\n**✨ Your Personalized Remedy:**\n{tip}\n\nRemember: This too shall pass, and you're stronger than you know! 💪"
        
        elif any(word in text for word in ['sad', 'depress', 'down', 'unhappy', 'miserable']):
            tip = random.choice(suggestions['sad'])
            response = f"📊 **Mood Analysis: Sadness Detected** 💔\n\nYour feelings are visiting, not staying forever 🌈. It's okay to not be okay! 🤗\n\n**✨ Your Personalized Remedy:**\n{tip}\n\nYou are worthy of joy, and brighter days are coming! 🌞"
        
        elif any(word in text for word in ['anxious', 'worry', 'nervous', 'panic', 'anxiety']):
            tip = random.choice(suggestions['anxious'])
            response = f"📊 **Mood Analysis: Anxiety Detected** 🌪️\n\nYour mind is trying to protect you, but you're safe right now 🛡️. Let's gently calm those waves! 🌊\n\n**✨ Your Personalized Remedy:**\n{tip}\n\nYou have everything within you to find peace in this moment! 🕊️"
        
        elif any(word in text for word in ['tired', 'exhaust', 'fatigue', 'sleepy', 'burnout']):
            tip = random.choice(suggestions['tired'])
            response = f"📊 **Mood Analysis: Tiredness Detected** 😴\n\nYour body and mind are asking for some loving care 💖. Time for a gentle refresh! 🌸\n\n**✨ Your Personalized Remedy:**\n{tip}\n\nRest is not laziness - it's self-love in action! 🌟"
        
        elif any(word in text for word in ['lonely', 'alone', 'isolated', 'no friends']):
            tip = random.choice(suggestions['lonely'])
            response = f"📊 **Mood Analysis: Loneliness Detected** 🌙\n\nConnection is waiting for you everywhere 🤝. You are never truly alone! 💫\n\n**✨ Your Personalized Remedy:**\n{tip}\n\nThe world is full of people waiting to meet someone as wonderful as you! 🌍"
        
        else:
            # General mood analysis response
            general_tips = [
                "🧘 **Mindful Moment**: Take 3 deep breaths and notice how you feel right now 🌬️. You're exactly where you need to be! 🌟",
                "💧 **Hydration Hug**: Drink a glass of water and stretch your body 🚰. Small acts of self-care create big changes! ✨",
                "🎵 **Soul Song**: Listen to one song that makes your heart happy 🎶. Music is instant soul medicine! 💖",
                "📝 **Heart Words**: Write one sentence about how you're feeling right now ✍️. Your truth is powerful! 🌈"
            ]
            tip = random.choice(general_tips)
            response = f"📊 **Mood Analysis: Curious & Open** 🔍\n\nThank you for sharing your feelings with me! 🤗 Every emotion is valid and temporary 🌈\n\n**✨ Quick Wellness Boost:**\n{tip}\n\nYou're doing better than you think, and I'm proud of you! 🎉"
    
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
    st.markdown("### 🚀 Quick Actions")
    
    if st.button("😌 Breathing Exercise", use_container_width=True):
        st.info("**4-7-8 Breathing Magic** 🌬️\nInhale 4s, Hold 7s, Exhale 8s ✨\nRepeat 4 times and feel the calm! 🕊️")
    
    if st.button("🎵 Music Break", use_container_width=True):
        st.info("**Soulful Sounds** 🎶\nTry: Calm piano 🎹, lo-fi beats 🎧, or nature sounds 🌊 for 5 mins of pure bliss! 💫")
    
    if st.button("📝 Journal Prompt", use_container_width=True):
        st.info("**Heart Exploration** ✍️\nWrite: 'Three beautiful things I'm grateful for today are...' 🌈 Let gratitude fill your heart! 💖")
    
    if st.button("🌞 Positive Affirmation", use_container_width=True):
        affirmations = [
            "🌟 **You are enough, just as you are!** 💫",
            "🌈 **Your feelings are valid and temporary!** ✨", 
            "💖 **You're doing better than you think!** 🎉",
            "🎯 **Every small step forward counts!** ⚡",
            "🌸 **You deserve love and happiness!** 💕"
        ]
        st.success(random.choice(affirmations))
    
    if st.button("🔄 Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.session_state.conversation_started = False
        st.rerun()

# Instructions
st.sidebar.markdown("---")
st.sidebar.markdown("### 💬 Conversation Ideas")
st.sidebar.markdown("- Your daily experiences 📖")
st.sidebar.markdown("- Feelings & emotions 💭")
st.sidebar.markswith("- Dreams & goals 🌟")
st.sidebar.markdown("- Anything on your heart 💖")

# Footer
st.sidebar.markdown("---")
st.sidebar.markdown("**💬 ChatLift**")
st.sidebar.markdown("*Lifting your mood, one chat at a time* 🌈")
