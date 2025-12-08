
import streamlit as st
#from grammar_checker import grammar_check
#from manasi_spelling import spell_checker
#from tone_checker import tone_check

# -------------------------
#  LOGIN PAGE FUNCTION
# -------------------------
def login_page():
    st.title("🔐 Login")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if username == "admin" and password == "1234":
            st.session_state["logged_in"] = True
            st.success("Login successful!")
        else:
            st.error("Incorrect username or password")


# -------------------------
#  ANALYZER PAGE FUNCTION
# -------------------------
def analyzer_page():
    st.title("✨ Genie — Text Analyzer")

    st.write("Grammar Check ✔ | Spell Check ✔ | Tone Detection ✔")

    # Store text area in session so we can clear it
    if "text" not in st.session_state:
        st.session_state["text"] = ""

    st.session_state["text"] = st.text_area("Enter your text here", st.session_state["text"], height=200)

    col1, col2 = st.columns(2)

    with col1:
        if st.button("Analyze Text"):
            user_text = st.session_state["text"]

            if user_text.strip() == "":
                st.warning("Please enter some text!")
            else:
                # Run all 3 functions
                #grammar_output = grammar_check(user_text)
                #spelling_output = spell_checker(grammar_output)
                #tone_output = tone_check(spelling_output)

                st.subheader("🔧 Grammar Correction")
                st.write(grammar_output)

                st.subheader("📝 Spell Correction")
                st.write(spelling_output)

                st.subheader("🎭 Tone Detection")
                st.write(tone_output)

    with col2:
        if st.button("Clear Text"):
            st.session_state["text"] = ""
            st.experimental_rerun()


# -------------------------
# MAIN APP FLOW
# -------------------------
def main():
    # Initialize login status
    if "logged_in" not in st.session_state:
        st.session_state["logged_in"] = False

    # If user not logged in → show login page
    if not st.session_state["logged_in"]:
        login_page()
    else:
        analyzer_page()


if __name__ == "__main__":
    main()