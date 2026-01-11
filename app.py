import streamlit as st
import json
import os
import hashlib

# ================= PAGE CONFIG =================
st.set_page_config(page_title="Create Account", layout="centered")

st.title("📝 Create Account")
st.write("Create your account to continue")

USERS_FILE = "users.json"

# ================= UTILS =================
def load_users():
    if os.path.exists(USERS_FILE):
        with open(USERS_FILE, "r") as f:
            return json.load(f)
    return {}

def save_users(users):
    with open(USERS_FILE, "w") as f:
        json.dump(users, f)

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# ================= FORM =================
with st.form("signup_form"):
    name = st.text_input("👤 Full Name")
    email = st.text_input("📧 Email")
    password = st.text_input("🔑 Password", type="password")
    confirm_password = st.text_input("🔑 Confirm Password", type="password")

    submit = st.form_submit_button("🚀 Create Account")

# ================= LOGIC =================
if submit:
    users = load_users()

    if not name or not email or not password:
        st.error("❌ All fields are required")

    elif password != confirm_password:
        st.error("❌ Passwords do not match")

    elif email in users:
        st.error("❌ Account already exists")

    else:
        users[email] = {
            "name": name,
            "password": hash_password(password)
        }
        save_users(users)

        st.success("✅ Account created successfully!")
        st.info("👉 Now you can login")
