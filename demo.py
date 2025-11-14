import streamlit as st
from datetime import datetime
from agent import generate_reply

st.set_page_config(page_title="AI Support Agent - Demo", layout="wide")
st.title("🤖 AI Support Agent - Demo")

# In-memory chat history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

with st.form("support_ticket_form"):
    st.subheader("📝 Submit Support Ticket")
    name = st.text_input("Name")
    email = st.text_input("Email")
    phone = st.text_input("Phone Number")
    subject = st.text_input("Subject")
    category = st.selectbox("Category", ["Billing", "Technical", "General"])
    priority = st.selectbox("Priority", ["Low", "Medium", "High"])
    message = st.text_area("Message / Query")
    submitted = st.form_submit_button("Submit")

if submitted and name and email and message:
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ai_reply = generate_reply(message)
    st.session_state.chat_history.append({
        "name": name,
        "email": email,
        "subject": subject,
        "category": category,
        "priority": priority,
        "message": message,
        "timestamp": timestamp,
        "ai_reply": ai_reply
    })

# Display chat history
st.subheader("💬 Chat History")
for chat in st.session_state.chat_history:
    st.markdown(f"**{chat['name']} ({chat['email']})**")
    st.markdown(f"Subject: {chat['subject']} | Category: {chat['category']} | Priority: {chat['priority']}")
    st.markdown(chat['message'])
    st.markdown(f"Timestamp: {chat['timestamp']}")
    st.markdown(f"**AI Reply:** {chat['ai_reply']}")
    st.markdown("---")
