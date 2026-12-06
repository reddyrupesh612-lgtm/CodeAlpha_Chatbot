import streamlit as st
from chatbot import FAQChatbot

# Page configuration
st.set_page_config(
    page_title="FAQ Chatbot",
    page_icon="🤖",
    layout="centered"
)

# Custom styling
st.markdown("""
<style>
.main {
    background-color: #f5f7fb;
}
.title {
    text-align: center;
    color: #2457a7;
    font-size: 38px;
    font-weight: bold;
}
.subtitle {
    text-align: center;
    color: #666666;
    font-size: 16px;
}
.stButton button {
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

# Load chatbot
@st.cache_resource
def load_chatbot():
    return FAQChatbot()

try:
    bot = load_chatbot()
except Exception as error:
    st.error(f"Unable to load chatbot: {error}")
    st.stop()

# Header
st.markdown(
    '<div class="title">🤖 FAQ Chatbot</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Ask questions and get instant answers using NLP</div>',
    unsafe_allow_html=True
)

st.divider()

# Sidebar
with st.sidebar:
    st.title("About Chatbot")

    st.write(
        "This chatbot uses Natural Language Processing "
        "and machine learning techniques to answer "
        "frequently asked questions."
    )

    st.subheader("Technologies")
    st.write("🐍 Python")
    st.write("🧠 NLTK")
    st.write("📊 Scikit-learn")
    st.write("🌐 Streamlit")

    st.divider()

    st.subheader("Example Questions")
    st.write("• What is Artificial Intelligence?")
    st.write("• What is Python?")
    st.write("• Explain Machine Learning")
    st.write("• What is NLP?")

    if st.button("Clear Conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Welcome message
if not st.session_state.messages:
    st.info(
        "Welcome! 👋 Ask me anything about "
        "Artificial Intelligence, Python, Machine Learning and more."
    )

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
user_question = st.chat_input("Type your question here...")

if user_question:

    # Display user question
    st.session_state.messages.append({
        "role": "user",
        "content": user_question
    })

    with st.chat_message("user"):
        st.markdown(user_question)

    # Generate chatbot response
    with st.chat_message("assistant"):
        with st.spinner("Finding the best answer..."):
            response = bot.get_response(user_question)

        st.markdown(response)

    # Save chatbot response
    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })