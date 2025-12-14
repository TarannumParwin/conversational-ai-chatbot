import streamlit as st
import os
from dotenv import load_dotenv

# --- LangChain Imports ---
from langchain_openai import ChatOpenAI 
from langchain.memory import ConversationBufferMemory
from langchain.chains import ConversationChain
from langchain.prompts import PromptTemplate 

# Load environment variables from .env file
load_dotenv()

# --- Custom CSS Function (Dark Theme) ---

def inject_custom_css():
    """Injects custom CSS for a dark, high-contrast, 'Gemini-like' sidebar."""
    st.markdown(
        """
        <style>
        /* 1. Ensure the default Streamlit theme is set to DARK for this CSS to shine */
        /* Go to Settings -> Theme -> Dark */
        
        /* 2. Custom Styling for the Sidebar */
        [data-testid="stSidebar"] {
            /* Dark background, contrasting with the main page */
            background-color: #1c1f24; 
            border-right: 1px solid #33363b; /* Subtle separator line */
            box-shadow: 2px 0px 5px rgba(0, 0, 0, 0.2); 
            color: #f0f2f6; /* Light text color */
        }

        /* 3. Style the Sidebar Header */
        [data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3 {
            color: #00bcd4; /* Bright Cyan/Teal for emphasis (AI look) */
            font-weight: 700;
            padding-top: 20px;
            padding-bottom: 10px;
            border-bottom: 2px solid #00bcd4; /* High-contrast bottom border */
            margin-bottom: 20px;
        }

        /* 4. Style the Clear Conversation Button */
        .stButton>button {
            width: 100%;
            height: 45px;
            border-radius: 10px;
            border: none;
            background-color: #3b3f46; /* Slightly lighter button background */
            color: #ff4b4b; /* Distinct red for the 'Clear' action */
            font-weight: bold;
            font-size: 16px;
            transition: background-color 0.2s;
        }
        .stButton>button:hover {
            background-color: #4a4f57; /* Hover effect */
            color: #ffa3a3;
        }

        /* 5. Style the Memory Dump Text Area */
        [data-testid="stSidebar"] textarea {
            background-color: #2b2f34; /* Darker background for the code/data box */
            border-radius: 8px;
            border: 1px solid #4a4f57;
            color: #d8d8d8; /* Light gray text */
            font-family: monospace;
            font-size: 12px;
        }

        /* Adjust Streamlit info boxes for dark mode visibility */
        .stAlert {
            background-color: #2b2f34 !important;
        }
        
        </style>
        """,
        unsafe_allow_html=True,
    )

# --- Functions (No changes needed here from previous version) ---

def initialize_conversation_chain():
    """Initializes the LLM and Conversation Chain, storing them in session state."""
    
    openai_api_key = os.getenv("OPENAI_API_KEY")
    if not openai_api_key:
        st.error("OpenAI API Key not found. Please set the OPENAI_API_KEY environment variable in your .env file.")
        st.stop()

    template = """You are a helpful and friendly AI assistant.
    
    Current conversation:
    {history}
    Human: {input}
    AI:"""

    llm = ChatOpenAI(
        temperature=0.7,
        model_name="gpt-3.5-turbo",
        openai_api_key=openai_api_key
    )

    st.session_state.memory = ConversationBufferMemory(
        memory_key="history"
    )

    st.session_state.conversation = ConversationChain(
        llm=llm,
        memory=st.session_state.memory,
        prompt=PromptTemplate(
            input_variables=["history", "input"],
            template=template,
        ),
        verbose=False
    )
    
    st.session_state.messages = [{"role": "assistant", "content": "Hello! I'm your AI chatbot. Ask me anything!"}]

# --- Streamlit App UI ---

# Set the page to wide layout for a modern feel
st.set_page_config(
    page_title="🤖 Conversational AI Chatbot",
    page_icon="💬",
    layout="wide" # Changed to wide for a larger canvas
)

# Inject the custom CSS
inject_custom_css()

st.title("💬 AI Chatbot with Memory")

# Initialize state if not present
if "conversation" not in st.session_state:
    initialize_conversation_chain()

# Display chat messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Handle user input
if user_input := st.chat_input("Ask anything..."):
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    try:
        with st.spinner("Thinking..."):
            response = st.session_state.conversation.predict(input=user_input)
        
        st.session_state.messages.append({"role": "assistant", "content": response})
        
        with st.chat_message("assistant"):
            st.markdown(response)

    except Exception as e:
        st.error(f"❌ API Error: {e.args[0]}") 
        st.info("The issue is still a full OpenAI quota. Please check your billing details on the OpenAI platform.")
        st.session_state.messages.pop() 


# --- Sidebar Tools (High-Contrast Style) ---
with st.sidebar:
    st.header("App Controls")
    
    if st.button("🔄 Clear Conversation & History"):
        if "memory" in st.session_state:
            del st.session_state.memory
        if "conversation" in st.session_state:
            del st.session_state.conversation
        if "messages" in st.session_state:
             del st.session_state.messages
        st.rerun()
        
    st.subheader("Internal Memory Dump")
    if "memory" in st.session_state:
        st.text_area("LangChain History", value=st.session_state.memory.buffer, height=200, key="memory_display")
    else:
        st.info("Memory not yet initialized.")