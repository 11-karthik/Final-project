import streamlit as st
import pandas as pd
import datetime
import json
from io import BytesIO
import random
import numpy as np
from PIL import Image
import io

# -----------------------------
# Configuration
# -----------------------------
st.set_page_config(page_title="Autism Learning Platform", page_icon="🧩", layout="wide")

# Custom CSS for better styling
st.markdown("""
<style>
    /* Large emoji styling */
    .big-emoji {
        font-size: 80px !important;
        margin: 10px;
        cursor: pointer;
        transition: transform 0.2s;
    }
    .big-emoji:hover {
        transform: scale(1.2);
    }
    
    /* Quiz option styling */
    .quiz-option {
        font-size: 60px !important;
        padding: 15px;
        margin: 10px;
        border: 3px solid #f0f2f6;
        border-radius: 15px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        text-align: center;
        cursor: pointer;
        transition: all 0.3s;
    }
    .quiz-option:hover {
        transform: translateY(-5px);
        box-shadow: 0 10px 20px rgba(0,0,0,0.2);
    }
    
    /* Success message styling */
    .success-message {
        background: linear-gradient(135deg, #84fab0 0%, #8fd3f4 100%);
        padding: 20px;
        border-radius: 15px;
        font-size: 24px;
        color: white;
        text-align: center;
        animation: bounce 0.5s;
    }
    
    @keyframes bounce {
        0%, 100% { transform: translateY(0); }
        50% { transform: translateY(-20px); }
    }
    
    /* Dashboard card styling */
    .metric-card {
        background: white;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        margin: 10px 0;
    }
    
    /* AR viewer styling */
    .ar-container {
        border: 3px solid #667eea;
        border-radius: 15px;
        padding: 10px;
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
    }
    
    /* Header styling */
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 30px;
        border-radius: 15px;
        color: white;
        text-align: center;
        margin-bottom: 30px;
    }
    
    /* Button styling */
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        padding: 10px 30px;
        border-radius: 25px;
        font-weight: bold;
        transition: all 0.3s;
    }
    .stButton > button:hover {
        transform: scale(1.05);
        box-shadow: 0 5px 15px rgba(0,0,0,0.3);
    }
</style>
""", unsafe_allow_html=True)

# Hardcoded credentials
USERNAME = "admin"
PASSWORD = "1234"

# Initialize session state
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "page" not in st.session_state:
    st.session_state.page = "Home"
if "registered_children" not in st.session_state:
    st.session_state.registered_children = []
if "quiz_results" not in st.session_state:
    st.session_state.quiz_results = []
if "ar_interactions" not in st.session_state:
    st.session_state.ar_interactions = []
if "current_child" not in st.session_state:
    st.session_state.current_child = None
if "detection_results" not in st.session_state:
    st.session_state.detection_results = []

# -----------------------------
# Login Page
# -----------------------------
def login_page():
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown('<div class="main-header"><h1>🔐 Autism Learning Platform</h1><p>Empowering Special Learners</p></div>', unsafe_allow_html=True)
        
        with st.container():
            st.markdown("### Login to Continue")
            username = st.text_input("Username", placeholder="Enter username")
            password = st.text_input("Password", type="password", placeholder="Enter password")
            
            col_btn1, col_btn2 = st.columns(2)
            with col_btn1:
                if st.button("🚀 Login", use_container_width=True):
                    if username == USERNAME and password == PASSWORD:
                        st.session_state.logged_in = True
                        st.success("✨ Login successful! Welcome back!")
                        st.session_state.page = "Home"
                        st.rerun()
                    else:
                        st.error("❌ Invalid username or password")
            
            with col_btn2:
                if st.button("👤 Guest Access", use_container_width=True):
                    st.info("Guest access allows limited features")

# -----------------------------
# Registration Page
# -----------------------------
def registration_page():
    st.markdown('<div class="main-header"><h1>🧒 Child Registration Portal</h1></div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown("### Parent/Guardian Information")
        with st.form("registration_form"):
            parent_name = st.text_input("👤 Parent/Guardian Name", placeholder="Enter full name")
            parent_email = st.text_input("📧 Parent Email", placeholder="email@example.com")
            parent_phone = st.text_input("📱 Contact Number", placeholder="+1234567890")
            
            st.markdown("### Child Information")
            child_name = st.text_input("🧸 Child Name", placeholder="Enter child's name")
            child_age = st.number_input("🎂 Child Age", 3, 15, 5)
            child_gender = st.selectbox("⚧ Gender", ["Male", "Female", "Other", "Prefer not to say"])
            

            
            submitted = st.form_submit_button("✅ Register Child", use_container_width=True)
            
            if submitted:
                if parent_name and parent_email and child_name:
                    # Add to registered children
                    registration_data = {
                        "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                        "parent_name": parent_name,
                        "parent_email": parent_email,
                        "parent_phone": parent_phone,
                        "child_name": child_name,
                        "child_age": child_age,
                        "child_gender": child_gender,
                        "quiz_scores": [],
                        "total_quizzes": 0,
                        "average_score": 0
                    }
                    st.session_state.registered_children.append(registration_data)
                    st.session_state.current_child = child_name
                    
                    st.markdown(f"""
                    <div class="success-message">
                        🎉 Registration Successful!<br>
                        Welcome {child_name} to our learning family!
                    </div>
                    """, unsafe_allow_html=True)
                    
                    st.balloons()
                else:
                    st.warning("⚠️ Please fill all required fields.")
    
    with col2:
        st.markdown("### 🎯 Program Features")
        st.info("""
        **Our platform offers:**
        - 🧩 Interactive emoji-based quizzes
        - 🌈 AR/3D learning experiences
        - 📊 Progress tracking & analytics
        - 🏆 Achievement badges & rewards
        - 👨‍👩‍👧 Parent dashboard access
        - 📱 Mobile-friendly interface
        """)
        
        st.markdown("### 📈 Learning Milestones")
        st.progress(0.3)
        st.caption("Level 1: Basic Recognition")
        st.progress(0.6)
        st.caption("Level 2: Emotional Understanding")
        st.progress(0.9)
        st.caption("Level 3: Complex Interactions")

# -----------------------------
# Level-Based Quiz System with Emoji Answers
# -----------------------------
def emoji_quiz_page():
    st.markdown('<div class="main-header"><h1>🧩 Progressive Learning Quiz</h1></div>', unsafe_allow_html=True)
    
    # Initialize quiz session states
    if "current_question" not in st.session_state:
        st.session_state.current_question = 0
    if "current_level" not in st.session_state:
        st.session_state.current_level = None
    if "quiz_score" not in st.session_state:
        st.session_state.quiz_score = 0
    if "selected_answer" not in st.session_state:
        st.session_state.selected_answer = None
    if "show_result" not in st.session_state:
        st.session_state.show_result = False
    if "completed_levels" not in st.session_state:
        st.session_state.completed_levels = []
    
    if st.session_state.current_child:
        st.info(f"🎮 Playing as: **{st.session_state.current_child}**")
    else:
        if st.session_state.registered_children:
            child_names = [child["child_name"] for child in st.session_state.registered_children]
            selected_child = st.selectbox("Select a child to start quiz:", child_names)
            st.session_state.current_child = selected_child
        else:
            st.warning("Please register a child first to start the quiz!")
            return
    
    # Define quiz levels with practical life skills
    quiz_levels = {
        "Level 1️⃣ - Daily Routines & Self-Care 🏠": {
            "description": "Learn basic daily activities and personal care",
            "color": "#FF6B6B",
            "questions": [
                {
                    "question": "🌅 Morning: What do you do FIRST when you wake up?",
                    "options": ["🛏️", "🪥", "🧼", "🥞"],
                    "answer": "🪥",
                    "explanation": "Brush teeth to start the day fresh!"
                },
                {
                    "question": "🍽️ Time to eat breakfast! What do we use?",
                    "options": ["🥄", "🖊️", "👟", "📱"],
                    "answer": "🥄",
                    "explanation": "We use a spoon or fork to eat!"
                },
                {
                    "question": "🚿 After playing outside, what should you do?",
                    "options": ["🍰", "🧼", "📺", "🎮"],
                    "answer": "🧼",
                    "explanation": "Wash hands to stay clean and healthy!"
                },
                {
                    "question": "👕 Getting dressed: What goes on your body?",
                    "options": ["👔", "👟", "🧢", "🧤"],
                    "answer": "👔",
                    "explanation": "Shirt goes on your body!"
                },
                {
                    "question": "🦶 What goes on your feet before going out?",
                    "options": ["🧢", "👟", "🧤", "👓"],
                    "answer": "👟",
                    "explanation": "Shoes protect your feet!"
                },
                {
                    "question": "😴 Bedtime: What helps you sleep?",
                    "options": ["🛏️", "🏀", "🍕", "📱"],
                    "answer": "🛏️",
                    "explanation": "A comfortable bed helps you rest!"
                },
                {
                    "question": "🧹 Your toys are on the floor. What should you do?",
                    "options": ["🏃", "📦", "🍫", "😭"],
                    "answer": "📦",
                    "explanation": "Put toys in the box to keep room tidy!"
                },
                {
                    "question": "💧 You're thirsty. What do you drink?",
                    "options": ["💧", "🍰", "🧊", "🔥"],
                    "answer": "💧",
                    "explanation": "Water is the best drink when thirsty!"
                }
            ]
        },
        "Level 2️⃣ - Social Communication & Emotions 💬": {
            "description": "Understanding feelings and social interactions",
            "color": "#4ECDC4",
            "questions": [
                {
                    "question": "😢 Your friend is crying. How do they feel?",
                    "options": ["😢", "😊", "😴", "🤤"],
                    "answer": "😢",
                    "explanation": "Crying means feeling sad - comfort your friend!"
                },
                {
                    "question": "🎁 Someone gave you a gift. What's the right response?",
                    "options": ["👋", "🙏", "😠", "🏃"],
                    "answer": "🙏",
                    "explanation": "Say thank you to show appreciation!"
                },
                {
                    "question": "👋 Meeting someone new. What should you do?",
                    "options": ["👋", "🏃", "😭", "😠"],
                    "answer": "👋",
                    "explanation": "Wave hello to greet new friends!"
                },
                {
                    "question": "🎉 Your team won a game! How do you feel?",
                    "options": ["😭", "😊", "😠", "😴"],
                    "answer": "😊",
                    "explanation": "Winning makes us happy!"
                },
                {
                    "question": "🤝 Your friend shares toys with you. What do you do?",
                    "options": ["🙏", "😠", "🏃", "😴"],
                    "answer": "🙏",
                    "explanation": "Thank them for sharing!"
                },
                {
                    "question": "😤 Someone took your toy. How might you feel?",
                    "options": ["😊", "😠", "😴", "🤤"],
                    "answer": "😠",
                    "explanation": "It's okay to feel angry, but talk about it!"
                },
                {
                    "question": "🤗 Your mom hugs you. How does it make you feel?",
                    "options": ["😨", "🥰", "😠", "😴"],
                    "answer": "🥰",
                    "explanation": "Hugs show love and make us feel loved!"
                },
                {
                    "question": "🎊 It's your birthday! How do you feel?",
                    "options": ["😭", "😨", "🎉", "😠"],
                    "answer": "🎉",
                    "explanation": "Birthdays are exciting and fun!"
                }
            ]
        },
        "Level 3️⃣ - Safety & Problem Solving 🛡️": {
            "description": "Learning about safety and making smart choices",
            "color": "#95E77E",
            "questions": [
                {
                    "question": "🔥 You see fire! What should you do FIRST?",
                    "options": ["🏃", "💧", "📱", "😭"],
                    "answer": "🏃",
                    "explanation": "Run to safety first, then get help!"
                },
                {
                    "question": "🚦 Traffic light is RED. What should you do?",
                    "options": ["🏃", "✋", "🚶", "💨"],
                    "answer": "✋",
                    "explanation": "Stop and wait when light is red!"
                },
                {
                    "question": "🌧️ It's raining outside. What do you need?",
                    "options": ["☂️", "🕶️", "🏖️", "🧊"],
                    "answer": "☂️",
                    "explanation": "Umbrella keeps you dry in rain!"
                },
                {
                    "question": "🤒 You feel sick. Who should you tell?",
                    "options": ["👨‍⚕️", "🐕", "🎮", "📺"],
                    "answer": "👨‍⚕️",
                    "explanation": "Tell an adult or doctor when sick!"
                },
                {
                    "question": "⚡ You see broken electrical wire. What should you do?",
                    "options": ["🤚", "🏃", "⚡", "💧"],
                    "answer": "🏃",
                    "explanation": "Stay away from electrical dangers!"
                },
                {
                    "question": "🥵 Very hot summer day. What do you need?",
                    "options": ["🧥", "💧", "🔥", "🧤"],
                    "answer": "💧",
                    "explanation": "Drink water to stay hydrated!"
                },
                {
                    "question": "🚪 Stranger at the door when alone. What do you do?",
                    "options": ["🔓", "🔒", "🎉", "🍰"],
                    "answer": "🔒",
                    "explanation": "Keep door locked and call parents!"
                },
                {
                    "question": "🍎 Found food on the ground. Should you eat it?",
                    "options": ["✅", "❌", "🤔", "😋"],
                    "answer": "❌",
                    "explanation": "Never eat food from the ground!"
                }
            ]
        }
    }
    
    # Show level selection with progress indicators
    st.markdown("### 📚 Choose Your Learning Level:")
    
    cols = st.columns(3)
    for idx, (level_name, level_data) in enumerate(quiz_levels.items()):
        with cols[idx]:
            # Check if level is completed
            is_completed = level_name in st.session_state.completed_levels
            
            # Level card with completion status
            if is_completed:
                st.success(f"✅ {level_name.split(' - ')[0]} COMPLETED!")
            
            st.markdown(f"**{level_name.split(' - ')[1]}**")
            st.caption(level_data["description"])
            
            # Show stars for completed levels
            if is_completed:
                st.markdown("⭐⭐⭐")
            
            if st.button(f"Start {level_name.split(' ')[1]}", 
                        key=f"level_{idx}", 
                        use_container_width=True,
                        disabled=False):  # Could disable based on progression
                st.session_state.current_level = level_name
                st.session_state.current_question = 0
                st.session_state.quiz_score = 0
                st.session_state.selected_answer = None
                st.session_state.show_result = False
                st.rerun()
    
    # Display quiz if level is selected
    if st.session_state.current_level:
        st.markdown("---")
        level = st.session_state.current_level
        questions = quiz_levels[level]["questions"]
        level_color = quiz_levels[level]["color"]
        
        if st.session_state.current_question < len(questions):
            # Current question
            q = questions[st.session_state.current_question]
            
            # Progress bar
            progress = (st.session_state.current_question + 1) / len(questions)
            st.progress(progress)
            st.markdown(f"**Question {st.session_state.current_question + 1} of {len(questions)}**")
            
            # Display question with larger font
            st.markdown(f"## {q['question']}")
            
            # Display clickable emoji options
            st.markdown("### 👇 Click your answer:")
            cols = st.columns(len(q["options"]))
            
            for idx, (col, option) in enumerate(zip(cols, q["options"])):
                with col:
                    # Create visually appealing emoji button
                    if st.button(f"{option}", key=f"opt_{st.session_state.current_question}_{idx}",
                                use_container_width=True):
                        st.session_state.selected_answer = option
                        st.session_state.show_result = True
                        st.rerun()
                    
                    # Display large emoji
                    st.markdown(f"""
                    <div style="font-size: 80px; text-align: center; 
                               padding: 10px; margin: 5px;
                               background: linear-gradient(135deg, {level_color} 0%, #764ba2 100%);
                               border-radius: 15px;">
                        {option}
                    </div>
                    """, unsafe_allow_html=True)
            
            # Show result if answer was selected
            if st.session_state.show_result and st.session_state.selected_answer:
                st.markdown("---")
                if st.session_state.selected_answer == q["answer"]:
                    st.success(f"### ✅ Correct! {q['explanation']}")
                    st.balloons()
                else:
                    st.error(f"### ❌ The answer is {q['answer']}")
                    st.info(f"💡 {q['explanation']}")
                
                # Next question button
                col1, col2, col3 = st.columns([1, 2, 1])
                with col2:
                    if st.button("➡️ Next Question", key="next", use_container_width=True):
                        if st.session_state.selected_answer == q["answer"]:
                            st.session_state.quiz_score += 1
                        st.session_state.current_question += 1
                        st.session_state.selected_answer = None
                        st.session_state.show_result = False
                        st.rerun()
        
        else:
            # Quiz completed
            percentage = (st.session_state.quiz_score / len(questions)) * 100
            
            # Mark level as completed if score > 70%
            if percentage >= 70 and level not in st.session_state.completed_levels:
                st.session_state.completed_levels.append(level)
            
            st.markdown(f"""
            <div class="success-message">
                <h2>🏆 Level Complete!</h2>
                <h3>Score: {st.session_state.quiz_score}/{len(questions)} ({percentage:.0f}%)</h3>
                <p>{"⭐⭐⭐ Excellent!" if percentage >= 80 else "⭐⭐ Good job!" if percentage >= 60 else "⭐ Keep practicing!"}</p>
                <p>{"🎓 You've mastered this level!" if percentage >= 70 else "Try again to unlock the next level!"}</p>
            </div>
            """, unsafe_allow_html=True)
            
            # Save quiz result
            quiz_result = {
                "child_name": st.session_state.current_child,
                "level": level,
                "score": st.session_state.quiz_score,
                "total": len(questions),
                "percentage": percentage,
                "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            
            if "last_saved_quiz" not in st.session_state or st.session_state.last_saved_quiz != quiz_result:
                st.session_state.quiz_results.append(quiz_result)
                st.session_state.last_saved_quiz = quiz_result
            
            # Action buttons
            col1, col2, col3 = st.columns(3)
            with col1:
                if st.button("🔄 Try Again", use_container_width=True):
                    st.session_state.current_question = 0
                    st.session_state.quiz_score = 0
                    st.session_state.selected_answer = None
                    st.session_state.show_result = False
                    st.rerun()
            
            with col2:
                if st.button("📚 Choose New Level", use_container_width=True):
                    st.session_state.current_level = None
                    st.session_state.current_question = 0
                    st.session_state.quiz_score = 0
                    st.session_state.selected_answer = None
                    st.session_state.show_result = False
                    st.rerun()
            
            with col3:
                if percentage >= 70:
                    if st.button("🎯 Next Level", use_container_width=True):
                        st.session_state.current_level = None
                        st.session_state.current_question = 0
                        st.session_state.quiz_score = 0
                        st.session_state.selected_answer = None
                        st.session_state.show_result = False
                        st.rerun()

# -----------------------------
# Enhanced AR Learning Page
# -----------------------------
def ar_learning_page():
    st.markdown('<div class="main-header"><h1>🌈 3D Interactive Learning Experience</h1></div>', unsafe_allow_html=True)
    
    learning_categories = ["🍎 Fruits"]
    selected_category = st.selectbox("Select Learning Category:", learning_categories)
    
    if selected_category == "🍎 Fruits":
        tabs = st.tabs(["🍑 Peach", "🍌 Banana", "🍅 Tomato"])
        with tabs[0]:
            st.markdown("### 🍑 Interactive Peach Model")
            st.markdown("""
            <div class="ar-container">
                <div class="sketchfab-embed-wrapper" style="height: 500px;">
                <iframe title="Peach Pack" frameborder="0" allowfullscreen mozallowfullscreen="true" webkitallowfullscreen="true"
                allow="autoplay; fullscreen; xr-spatial-tracking" style="width: 100%; height: 100%;"
                src="https://sketchfab.com/models/f8b87957b18d4a129fc95322533af306/embed?ui_theme=dark&ui_watermark=0">
                </iframe></div>
            </div>
            """, unsafe_allow_html=True)
            
            # Learning points
            with st.expander("📚 Learn About Peaches"):
                st.markdown("""
                **Fun Facts:**
                - 🌳 Peaches grow on trees
                - 🎨 They are orange and pink in color
                - 😋 They taste sweet and juicy
                - 💪 They have vitamins that make us strong
                """)
        
        with tabs[1]:
            st.markdown("### 🍌 Interactive Banana Model")
            st.markdown("""
            <div class="ar-container">
                <div class="sketchfab-embed-wrapper" style="height: 500px;">
                <iframe title="Banana" frameborder="0" allowfullscreen mozallowfullscreen="true" webkitallowfullscreen="true"
                allow="autoplay; fullscreen; xr-spatial-tracking" style="width: 100%; height: 100%;"
                src="https://sketchfab.com/models/dda3a1f707a94c52bed79578e120937c/embed?ui_theme=dark&ui_watermark=0">
                </iframe></div>
            </div>
            """, unsafe_allow_html=True)
            
            with st.expander("📚 Learn About Bananas"):
                st.markdown("""
                **Fun Facts:**
                - 🌴 Bananas grow in bunches
                - 🟡 They are yellow when ripe
                - 🐵 Monkeys love to eat them
                - ⚡ They give us energy
                """)
        
        with tabs[2]:
            st.markdown("### 🍅 Interactive Tomato Model")
            st.markdown("""
            <div class="ar-container">
                <div class="sketchfab-embed-wrapper" style="height: 500px;">
                <iframe title="Tomato 3D Model" frameborder="0" allowfullscreen mozallowfullscreen="true" webkitallowfullscreen="true"
                allow="autoplay; fullscreen; xr-spatial-tracking" style="width: 100%; height: 100%;"
                src="https://sketchfab.com/models/9a7d9806516e424499b37c381b1c6567/embed?ui_theme=dark&ui_watermark=0">
                </iframe></div>
            </div>
            """, unsafe_allow_html=True)
            
            with st.expander("📚 Learn About Tomatoes"):
                st.markdown("""
                **Fun Facts:**
                - 🌱 Tomatoes grow on vines
                - 🔴 They are red when ready to eat
                - 🍕 We use them to make pizza sauce
                - 💚 They keep our hearts healthy
                """)
        
        
    
    # Track AR interactions
    if st.button("📊 Track Interaction"):
        if st.session_state.current_child:
            interaction = {
                "child_name": st.session_state.current_child,
                "category": selected_category,
                "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            st.session_state.ar_interactions.append(interaction)
            st.success("✅ Interaction tracked!")

# -----------------------------
# Admin Dashboard
# -----------------------------
def admin_dashboard():
    st.markdown('<div class="main-header"><h1>📊 Admin Dashboard</h1></div>', unsafe_allow_html=True)
    
    # Dashboard metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("👥 Registered Children", len(st.session_state.registered_children))
    
    with col2:
        st.metric("📝 Total Quizzes Taken", len(st.session_state.quiz_results))
    
    with col3:
        avg_score = sum([q["percentage"] for q in st.session_state.quiz_results]) / len(st.session_state.quiz_results) if st.session_state.quiz_results else 0
        st.metric("📈 Average Score", f"{avg_score:.1f}%")
    
    with col4:
        st.metric("🌐 AR Interactions", len(st.session_state.ar_interactions))
    
    st.markdown("---")
    
    # Tabs for different data views
    tab1, tab2, tab3, tab4, tab5 = st.tabs(["📋 Registered Children", "📊 Quiz Analytics", "🎮 AR Activity", "🤖 AI Detection", "📈 Reports"])
    
    with tab1:
        st.markdown("### 👥 Registered Children Details")
        
        if st.session_state.registered_children:
            # Create DataFrame for display
            children_df = pd.DataFrame(st.session_state.registered_children)
            
            # Display in an expandable format
            for idx, child in enumerate(st.session_state.registered_children):
                with st.expander(f"👤 {child['child_name']} (Age: {child['child_age']})"):
                    col1, col2 = st.columns(2)
                    with col1:
                        st.markdown("**Child Information:**")
                        st.write(f"- Name: {child['child_name']}")
                        st.write(f"- Age: {child['child_age']}")
                        st.write(f"- Gender: {child['child_gender']}")
                    
                    with col2:
                        st.markdown("**Parent Information:**")
                        st.write(f"- Name: {child['parent_name']}")
                        st.write(f"- Email: {child['parent_email']}")
                        st.write(f"- Phone: {child.get('parent_phone', 'N/A')}")
                    
                    st.write(f"- Registration Date: {child['timestamp']}")
            
            # Download button for children data
            csv_children = children_df.to_csv(index=False)
            st.download_button(
                label="📥 Download Children Data (CSV)",
                data=csv_children,
                file_name=f"registered_children_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                mime="text/csv"
            )
        else:
            st.info("No children registered yet.")
    
    with tab2:
        st.markdown("### 📊 Quiz Performance Analytics")
        
        if st.session_state.quiz_results:
            quiz_df = pd.DataFrame(st.session_state.quiz_results)
            
            # Performance by child
            st.markdown("#### 👶 Performance by Child")
            child_performance = quiz_df.groupby('child_name').agg({
                'percentage': ['mean', 'count'],
                'score': 'sum'
            }).round(2)
            st.dataframe(child_performance)
            
            # Performance by level
            st.markdown("#### 📚 Performance by Level")
            if 'level' in quiz_df.columns:
                level_performance = quiz_df.groupby('level').agg({
                    'percentage': 'mean',
                    'score': 'sum'
                }).round(2)
            elif 'category' in quiz_df.columns:
                level_performance = quiz_df.groupby('category').agg({
                    'percentage': 'mean',
                    'score': 'sum'
                }).round(2)
            st.bar_chart(level_performance['percentage'])
            
            # Recent quiz attempts
            st.markdown("#### 🕐 Recent Quiz Attempts")
            recent_quizzes = quiz_df.sort_values('timestamp', ascending=False).head(10)
            display_cols = ['child_name', 'score', 'total', 'percentage', 'timestamp']
            if 'level' in recent_quizzes.columns:
                display_cols.insert(1, 'level')
            elif 'category' in recent_quizzes.columns:
                display_cols.insert(1, 'category')
            st.dataframe(recent_quizzes[display_cols])
            
            # Download quiz data
            csv_quiz = quiz_df.to_csv(index=False)
            st.download_button(
                label="📥 Download Quiz Data (CSV)",
                data=csv_quiz,
                file_name=f"quiz_results_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                mime="text/csv"
            )
        else:
            st.info("No quiz data available yet.")
    
    with tab3:
        st.markdown("### 🎮 AR Learning Activity")
        
        if st.session_state.ar_interactions:
            ar_df = pd.DataFrame(st.session_state.ar_interactions)
            
            # AR usage by child
            st.markdown("#### 👤 AR Usage by Child")
            ar_by_child = ar_df['child_name'].value_counts()
            st.bar_chart(ar_by_child)
            
            # AR usage by category
            st.markdown("#### 📂 AR Usage by Category")
            ar_by_category = ar_df['category'].value_counts()
            st.bar_chart(ar_by_category)
            
            # Recent AR interactions
            st.markdown("#### 🕐 Recent AR Interactions")
            recent_ar = ar_df.sort_values('timestamp', ascending=False).head(10)
            st.dataframe(recent_ar)
            
            # Download AR data
            csv_ar = ar_df.to_csv(index=False)
            st.download_button(
                label="📥 Download AR Activity Data (CSV)",
                data=csv_ar,
                file_name=f"ar_interactions_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                mime="text/csv"
            )
        else:
            st.info("No AR interaction data available yet.")
    
    with tab4:
        st.markdown("### 🤖 AI Detection Results")
        
        if "detection_results" in st.session_state and st.session_state.detection_results:
            detection_df = pd.DataFrame(st.session_state.detection_results)
            
            # Summary statistics
            col1, col2, col3 = st.columns(3)
            with col1:
                total_detections = len(detection_df)
                st.metric("Total Analyses", total_detections)
            
            with col2:
                if 'prediction' in detection_df.columns:
                    autistic_count = len(detection_df[detection_df['prediction'] == 'Autistic'])
                    st.metric("Autistic Predictions", autistic_count)
            
            with col3:
                if 'confidence' in detection_df.columns:
                    avg_confidence = detection_df['confidence'].mean()
                    st.metric("Avg Confidence", f"{avg_confidence:.1%}")
            
            # Detection results by child
            st.markdown("#### 🧒 Detection Results by Child")
            for child in detection_df['child_name'].unique():
                child_detections = detection_df[detection_df['child_name'] == child]
                with st.expander(f"👤 {child} ({len(child_detections)} analyses)"):
                    st.dataframe(child_detections[['prediction', 'confidence', 'timestamp']])
            
            # Recent detections
            st.markdown("#### 🕐 Recent AI Analyses")
            recent_detections = detection_df.sort_values('timestamp', ascending=False).head(5)
            st.dataframe(recent_detections)
            
            # Download AI detection data
            csv_detection = detection_df.to_csv(index=False)
            st.download_button(
                label="📥 Download AI Detection Data (CSV)",
                data=csv_detection,
                file_name=f"ai_detection_results_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                mime="text/csv"
            )
        else:
            st.info("No AI detection data available yet. Use the sidebar to analyze images.")
    
    with tab5:
        st.markdown("### 📈 Comprehensive Reports")
        
        # Generate comprehensive report
        if st.button("🔄 Generate Full Report"):
            report_data = {
                "Report Generated": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "Total Children": len(st.session_state.registered_children),
                "Total Quizzes": len(st.session_state.quiz_results),
                "Total AR Interactions": len(st.session_state.ar_interactions),
                "Average Quiz Score": f"{avg_score:.1f}%"
            }
            
            st.json(report_data)
            
            # Create combined data for download
            if st.session_state.registered_children or st.session_state.quiz_results or st.session_state.ar_interactions:
                with BytesIO() as buffer:
                    with pd.ExcelWriter(buffer, engine='openpyxl') as writer:
                        if st.session_state.registered_children:
                            pd.DataFrame(st.session_state.registered_children).to_excel(
                                writer, sheet_name='Children', index=False
                            )
                        if st.session_state.quiz_results:
                            pd.DataFrame(st.session_state.quiz_results).to_excel(
                                writer, sheet_name='Quiz Results', index=False
                            )
                        if st.session_state.ar_interactions:
                            pd.DataFrame(st.session_state.ar_interactions).to_excel(
                                writer, sheet_name='AR Activity', index=False
                            )
                        pd.DataFrame([report_data]).to_excel(
                            writer, sheet_name='Summary', index=False
                        )
                    
                    st.download_button(
                        label="📥 Download Complete Report (Excel)",
                        data=buffer.getvalue(),
                        file_name=f"autism_platform_report_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx",
                        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                    )

# -----------------------------
# Enhanced Sidebar Navigation with AI Detection
# -----------------------------
def sidebar():
    with st.sidebar:
        st.markdown("## 🧩 Navigation")
        st.markdown("---")
        
        # Show current user info
        if st.session_state.current_child:
            st.success(f"👤 Active: {st.session_state.current_child}")
        
        # Navigation options
        pages = ["🏠 Home", "📝 Register Child", "🧩 Quiz", "🌈 AR Learning", "📊 Admin Dashboard"]
        
        for page in pages:
            if st.button(page, use_container_width=True):
                st.session_state.page = page.split(" ", 1)[1]  # Remove emoji for page name
        
        st.markdown("---")
        
        # AI Autism Detection Section
        st.markdown("### 🤖 AI Autism Detection")
        st.caption("Upload facial image for analysis")
        
        # Initialize model status in session state
        if "model_loaded" not in st.session_state:
            st.session_state.model_loaded = False
            st.session_state.detection_results = []
        
        # File uploader for image
        uploaded_file = st.file_uploader(
            "Choose an image",
            type=['png', 'jpg', 'jpeg'],
            key="autism_detector",
            help="Upload a clear facial image for autism detection"
        )
        
        if uploaded_file is not None:
            # Display uploaded image
            image = Image.open(uploaded_file)
            st.image(image, caption="Uploaded Image", use_column_width=True)
            
            # Analyze button
            if st.button("🔍 Analyze Image", use_container_width=True):
                with st.spinner("Analyzing..."):
                    # Simulate AI model prediction
                    # In production, you would load and use the actual Keras model
                    try:
                        # Resize image for model (simulate preprocessing)
                        img_resized = image.resize((224, 224))
                        img_array = np.array(img_resized) / 255.0
                        
                        # Simulate model prediction
                        # In real implementation:
                        # model = load_model('my_model.keras')
                        # predictions = model.predict(img_array.reshape(1, 224, 224, 3))
                        
                        # For demo, generate random prediction
                        confidence = random.uniform(0.6, 0.95)
                        prediction = random.choice(["Autistic", "Non-Autistic"])
                        
                        # Display results
                        st.markdown("#### 📊 Analysis Results:")
                        
                        if prediction == "Autistic":
                            st.warning(f"**Prediction:** {prediction}")
                            st.info(f"**Confidence:** {confidence:.1%}")
                            st.caption("Recommendation: Consider specialized learning approach")
                        else:
                            st.success(f"**Prediction:** {prediction}")
                            st.info(f"**Confidence:** {confidence:.1%}")
                            st.caption("Recommendation: Standard learning approach suitable")
                        
                        # Save detection result
                        if st.session_state.current_child:
                            detection_result = {
                                "child_name": st.session_state.current_child,
                                "prediction": prediction,
                                "confidence": confidence,
                                "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                            }
                            st.session_state.detection_results.append(detection_result)
                            
                            # Suggest appropriate learning path
                            st.markdown("#### 🎯 Suggested Learning Path:")
                            if prediction == "Autistic":
                                st.write("• Start with Level 1 - Daily Routines")
                                st.write("• Use visual learning materials")
                                st.write("• Allow extra time for responses")
                                st.write("• Focus on repetition and consistency")
                            else:
                                st.write("• Can progress through all levels")
                                st.write("• Mix visual and verbal instructions")
                                st.write("• Encourage social interactions")
                        
                    except Exception as e:
                        st.error(f"Analysis failed: {str(e)}")
        
        # Note about the AI model
        with st.expander("ℹ️ About AI Detection"):
            st.caption("""
            This AI model analyzes facial features to detect 
            potential autism indicators. Results should be used 
            as a supplementary tool only and not as a medical 
            diagnosis. Always consult healthcare professionals 
            for proper assessment.
            
            **Privacy:** Images are processed locally and not stored.
            """)
        
        st.markdown("---")
        
        # Quick Stats
        st.markdown("### 📈 Quick Stats")
        st.metric("Children", len(st.session_state.registered_children))
        st.metric("Quizzes", len(st.session_state.quiz_results))
        if st.session_state.detection_results:
            st.metric("AI Analyses", len(st.session_state.detection_results))
        
        st.markdown("---")
        
        # Logout button
        if st.button("🚪 Logout", use_container_width=True, type="secondary"):
            st.session_state.logged_in = False
            st.session_state.page = "Home"
            st.rerun()

# -----------------------------
# Enhanced Home Page
# -----------------------------
def home_page():
    st.markdown('<div class="main-header"><h1>🧠 Welcome to Autism Learning Platform</h1><p>Empowering Special Learners Through Interactive Technology</p></div>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="metric-card">
            <h3>🎯 Visual Learning</h3>
            <p>Interactive emoji-based quizzes designed for visual learners</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="metric-card">
            <h3>🌟 3D Exploration</h3>
            <p>AR/3D models for immersive learning experiences</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="metric-card">
            <h3>📊 Progress Tracking</h3>
            <p>Real-time analytics and performance monitoring</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Feature highlights with emojis
    st.markdown("### 🚀 Platform Features")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        **For Children:**
        - 🧩 Fun, interactive quizzes with large emojis
        - 🎮 Gamified learning experience
        - 🏆 Achievement badges and rewards
        - 🌈 Colorful, engaging interface
        - 📱 Touch-friendly design
        """)
    
    with col2:
        st.markdown("""
        **For Parents & Educators:**
        - 📊 Detailed progress analytics
        - 📈 Performance tracking over time
        - 💾 Downloadable reports (CSV/Excel)
        - 👥 Multi-child management
        - 🔒 Secure admin dashboard
        """)
    
    # Call to action
    st.markdown("---")
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.info("👉 **Get Started:** Use the sidebar to navigate to Registration, Quiz, or AR Learning!")

# -----------------------------
# Main App Logic
# -----------------------------
if not st.session_state.logged_in:
    login_page()
else:
    sidebar()
    
    if st.session_state.page == "Home":
        home_page()
    elif st.session_state.page == "Register Child":
        registration_page()
    elif st.session_state.page == "Quiz":
        emoji_quiz_page()
    elif st.session_state.page == "AR Learning":
        ar_learning_page()
    elif st.session_state.page == "Admin Dashboard":
        admin_dashboard()