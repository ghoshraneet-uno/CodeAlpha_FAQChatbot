# ==========================================
# CODEALPHA FAQ CHATBOT
# STREAMLIT APPLICATION
# ==========================================

import streamlit as st

from chatbot import get_response


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AI FAQ Chatbot",
    page_icon="🤖",
    layout="wide"
)


# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.stApp {
    background-color: #f4f7fb;
}

.main-title {
    text-align: center;
    color: #174ea6;
    font-size: 38px;
    font-weight: bold;
}

.subtitle {
    text-align: center;
    color: #555;
    font-size: 17px;
}

.stChatMessage {
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# HEADER
# ==========================================

st.markdown(
    '<div class="main-title">🤖 AI FAQ Chatbot</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Ask questions about CodeAlpha Internship and College/University'
    '</div>',
    unsafe_allow_html=True
)

st.divider()


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.title("⚙️ Settings")

    category = st.selectbox(
        "Select FAQ Category",
        [
            "Both",
            "CodeAlpha",
            "College"
        ]
    )

    st.divider()

    st.subheader("About")

    st.write(
        "This chatbot uses Natural Language Processing "
        "and Machine Learning to find answers to user questions."
    )

    st.write("**Developer:** Raneet Ghosh")

    st.write("**Project:** CodeAlpha Task 2")

    st.divider()

    if st.button(
        "🗑️ Clear Chat",
        use_container_width=True
    ):

        st.session_state.messages = []

        st.rerun()


# ==========================================
# INITIALIZE CHAT HISTORY
# ==========================================

if "messages" not in st.session_state:

    st.session_state.messages = []


# ==========================================
# WELCOME MESSAGE
# ==========================================

if not st.session_state.messages:

    st.info(
        "👋 Welcome! I'm your AI FAQ Assistant. "
        "Ask me anything about CodeAlpha internships "
        "or college/university."
    )


# ==========================================
# DISPLAY CHAT HISTORY
# ==========================================

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])


# ==========================================
# USER INPUT
# ==========================================

user_question = st.chat_input(
    "Type your question here..."
)


# ==========================================
# PROCESS USER QUESTION
# ==========================================

if user_question:

    # Display user question

    st.session_state.messages.append({
        "role": "user",
        "content": user_question
    })

    with st.chat_message("user"):

        st.markdown(user_question)

    # Generate chatbot response

    result = get_response(
        user_question,
        category
    )

    answer = result["answer"]

    with st.chat_message("assistant"):

        st.markdown(answer)

        if result["matched_question"]:

            with st.expander("View matching FAQ"):

                st.write(
                    result["matched_question"]
                )

                st.write(
                    f"Category: {result['category']}"
                )

                st.write(
                    f"Confidence: {result['confidence']}%"
                )

    # Save assistant response

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.markdown(
    "<center>Developed by Raneet Ghosh | "
    "CodeAlpha Artificial Intelligence Internship</center>",
    unsafe_allow_html=True
)