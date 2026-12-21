import hmac
import streamlit as st
#PASSWORD GATE
def check_password():
  if st.session_state.get("authenticated"):
    return True
    
    st.title("Locked")
    pwd = st.text_input("Enter password:", type="password")
    
    if pwd:
      if hmac.compare_digest(pwd, st.secrets["APP_PASSWORD"]):
        st.session_state["authenticated"] = True
        st.rerun()
      else:
        st.error("Incorrect Password")
      return False

if not check_password():
  st.stop()


# DATABASE
database = {
  "Test1" : "0-1L",
  "Test2" : "0-1L" ,
}

st.title("Lookup")

if st.button("Lock"):
  st.session_state["authenticated"] = False
  st.rerun()

query = st.text_input("Search").strip().lower()

if query:
  words = query.split()
  matches = {
    k: v for k, v in database.items()
    if all(w in k.lower() for w in words)
  }
  if matches:
    for key, value in matches.items():
      st.success(f"**{key}:** {value}")
  else:
    st. warning("No matches found")
    
    
