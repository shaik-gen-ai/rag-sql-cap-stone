import streamlit as st
import requests

FLASK_API_URL = "http://localhost:5000"

st.set_page_config(
    page_title="Healthcare AI Assistant",
    layout="wide"
)

st.title("🏥 Healthcare AI Support Assistant")

# ---------------------------------------------------
# Session State
# ---------------------------------------------------

if "token" not in st.session_state:
    st.session_state.token = None

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# ---------------------------------------------------
# LOGIN SECTION
# ---------------------------------------------------

if not st.session_state.token:

    st.subheader("🔐 Login")

    email = st.text_input("Email")

    password = st.text_input(
        "Password",
        type="password"
    )

    if st.button("Login"):

        try:

            response = requests.post(
                f"{FLASK_API_URL}/login",
                json={
                    "email": email,
                    "password": password
                }
            )

            result = response.json()

            if response.status_code == 200:

                st.session_state.token = result[
                    "access_token"
                ]

                st.success("Login Successful")

                st.rerun()

            else:
                st.error(result.get("error"))

        except Exception as e:

            st.error(f"Login Failed: {str(e)}")

# ---------------------------------------------------
# CHAT SECTION
# ---------------------------------------------------

else:

    st.subheader("💬 Ask Healthcare Questions")

    # Logout
    if st.button("Logout"):

        st.session_state.token = None
        st.session_state.chat_history = []

        st.rerun()

    # User Input
    user_query = st.chat_input(
        "Ask about orders, manuals, compliance, warranty..."
    )

    # Display Existing Chat History
    for chat in st.session_state.chat_history:

        with st.chat_message(chat["role"]):
            st.markdown(chat["content"])

    # Handle User Query
    if user_query:

        # Add User Message
        st.session_state.chat_history.append(
            {
                "role": "user",
                "content": user_query
            }
        )

        with st.chat_message("user"):
            st.markdown(user_query)

        try:

            response = requests.post(
                f"{FLASK_API_URL}/chat",
                headers={
                    "Authorization":
                    f"Bearer {st.session_state.token}"
                },
                json={
                    "query": user_query
                }
            )

            result = response.json()

            assistant_response = result.get(
                "response",
                "No response received"
            )

        except Exception as e:

            assistant_response = (
                f"API Error: {str(e)}"
            )

        # Add Assistant Message
        st.session_state.chat_history.append(
            {
                "role": "assistant",
                "content": assistant_response
            }
        )

        with st.chat_message("assistant"):
            st.markdown(assistant_response)