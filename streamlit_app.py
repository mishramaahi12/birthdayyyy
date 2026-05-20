import streamlit as st
import random
import time

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="Birthday Surprise",
    page_icon="🎂",
    layout="centered"
)

# ---------------- CSS ----------------

st.markdown("""

<style>

body {

    background:
    linear-gradient(
    135deg,
    #141e30,
    #243b55);

}

.main {

    background:
    linear-gradient(
    135deg,
    #141e30,
    #243b55);

    color: white;

}

.title {

    text-align: center;

    font-size: 60px;

    font-weight: bold;

    color: gold;

    text-shadow:
    0 0 20px orange,
    0 0 40px gold;

}

.name {

    text-align: center;

    font-size: 40px;

    color: pink;

    font-weight: bold;

}

.message {

    text-align: center;

    font-size: 26px;

    color: cyan;

    margin-top: 20px;

}

.final {

    text-align: center;

    font-size: 35px;

    color: gold;

    font-weight: bold;

    margin-top: 50px;

}

.reason-box {

    background:
    rgba(255,255,255,0.1);

    padding: 20px;

    border-radius: 20px;

    margin-top: 30px;

    box-shadow:
    0 0 20px rgba(255,255,255,0.2);

}

.stButton > button {

    width: 100%;

    border-radius: 15px;

    height: 60px;

    font-size: 20px;

    background: #ff4081;

    color: white;

    border: none;

    transition: 0.3s;

}

.stButton > button:hover {

    background: #ff0066;

    transform: scale(1.05);

}

.heart {

    position: fixed;

    color: red;

    animation:
    float 6s linear infinite;

    opacity: 0.8;

}

@keyframes float {

    from {

        transform:
        translateY(100vh);

    }

    to {

        transform:
        translateY(-100vh);

    }

}

@keyframes heartbeat {

    0% {

        transform: scale(1);

    }

    25% {

        transform: scale(1.05);

    }

    50% {

        transform: scale(1.12);

    }

    75% {

        transform: scale(1.05);

    }

    100% {

        transform: scale(1);

    }

}

</style>

""", unsafe_allow_html=True)

# ---------------- FLOATING HEARTS ----------------

for i in range(20):

    st.markdown(
    f"""

    <div class='heart'
    style='
    left:{random.randint(0,100)}%;
    font-size:{random.randint(20,50)}px;
    animation-delay:
    {random.randint(0,5)}s;'>

    ❤️

    </div>

    """,
    unsafe_allow_html=True
    )

# ---------------- TITLE ----------------

st.markdown(
'<div class="title">🎁 Birthday Surprise 🎁</div>',
unsafe_allow_html=True
)

st.write("")

# ---------------- INPUT ----------------

name = st.text_input(
"Enter Your Name"
)

# ---------------- WISHES ----------------

wishes = [

    "You make life beautiful 💖",
    "Your smile is magical ✨",
    "I’m lucky to have you ❤️",
    "You deserve endless happiness 🌸",
    "You are truly special 💕",
    "Every moment with you is precious 🌹",
    "You are my favorite person 💖"

]

gift_messages = [

    "💖 Surprise Love For You 💖",
    "🎂 Cake For You 🎂",
    "🌹 Endless Happiness 🌹",
    "✨ Dreams Come True ✨",
    "💝 Lots Of Love 💝"

]

# ---------------- START BUTTON ----------------

if st.button("Start Surprise ✨"):

    st.session_state.started = True

# ---------------- MAIN CONTENT ----------------

if "started" in st.session_state:

    st.balloons()

    st.markdown(
    '<div class="title">'
    '🎂 Happy Birthday 🎉'
    '</div>',
    unsafe_allow_html=True
    )

    st.markdown(
    f'<div class="name">{name}</div>',
    unsafe_allow_html=True
    )

    st.markdown(
    '<div class="message">'
    'Wishing you happiness, '
    'success and unforgettable '
    'memories ✨'
    '</div>',
    unsafe_allow_html=True
    )

    st.markdown(
    '<div style="text-align:center;'
    'font-size:120px;">🎂</div>',
    unsafe_allow_html=True
    )

    # ---------------- ANIMATED WISHES ----------------

    placeholder = st.empty()

    for i in range(5):

        placeholder.markdown(
        f'<div class="message">'
        f'{random.choice(wishes)}'
        f'</div>',
        unsafe_allow_html=True
        )

        time.sleep(1)

    # ---------------- BUTTONS ----------------

    col1, col2 = st.columns(2)

    with col1:

        if st.button("💌 Special Wish"):

            st.success(
            random.choice(wishes)
            )

    with col2:

        if st.button("🎁 Open Gift"):

            st.success(
            random.choice(gift_messages)
            )

    col3, col4 = st.columns(2)

    with col3:

        if st.button("❤️ Secret Message"):

            st.warning(
            "No matter what happens,\n"
            "I will always care for you ❤️"
            )

    with col4:

        if st.button("💖 Love Letter"):

            st.markdown("""

            # 💖 My Letter To You 💖

            No matter where life takes us,
            I always want to see you smile.

            You are one of the most beautiful
            parts of my life ❤️

            I feel lucky every single day
            because of you ✨

            """)

    # ---------------- AUTO I LOVE YOU ----------------

    time.sleep(2)

    st.markdown(
    """

    <div style='
    text-align:center;
    font-size:80px;
    font-weight:bold;
    color:red;
    margin-top:60px;
    padding:40px;
    border-radius:30px;
    background:
    linear-gradient(
    135deg,
    rgba(255,0,100,0.2),
    rgba(255,255,255,0.1));
    box-shadow:
    0 0 30px red,
    0 0 60px pink,
    0 0 100px red;
    animation:
    heartbeat 1s infinite;'>

    ❤️ I LOVE YOU ❤️

    </div>

    """,
    unsafe_allow_html=True
    )

    # ---------------- WHY SPECIAL ----------------

    st.markdown("""

    <div class="reason-box">

    <h2 style="
    color:pink;
    text-align:center;">

    💖 Why You Are Special 💖

    </h2>

    <ul style="
    font-size:22px;
    line-height:2;">

    <li>Your smile makes everything better 😊</li>

    <li>You make every moment beautiful ✨</li>

    <li>You are my comfort and happiness ❤️</li>

    <li>You make my life complete 🌹</li>

    </ul>

    </div>

    """, unsafe_allow_html=True)

    # ---------------- FINAL MESSAGE ----------------

    st.markdown(
    '<div class="final">'
    '🌍 You Mean The World To Me 🌍'
    '</div>',
    unsafe_allow_html=True
    )