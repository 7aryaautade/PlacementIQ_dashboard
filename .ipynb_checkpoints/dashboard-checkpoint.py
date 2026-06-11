import streamlit as st

# ---------------- CONFIG ----------------
st.set_page_config(page_title="Placement Dashboard", layout="wide")

# ---------------- CSS ----------------
st.markdown(
    """
    <style>
    .main {
        background-color: #fff44f;
    }

    .block-container {
        padding-top: 2rem;
    }

    h1, h2, h3 {
        color: black;
        font-weight: 800;
    }

    .subtitle {
        color: white;
        font-style: italic;
        font-size: 16px;
    }

    .card {
        background: rgba(255,255,255,0.15);
        padding: 20px;
        border-radius: 15px;
        margin-bottom: 15px;
        backdrop-filter: blur(10px);
    }

    .sidebar .sidebar-content {
        background-color: black;
    }

    </style>
    """,
    unsafe_allow_html=True
)

# ---------------- SIDEBAR ----------------
st.sidebar.title("NAVIGATION")
menu = st.sidebar.radio("", ["Home", "Placement", "Dashboard", "Profile"])

# ---------------- HOME ----------------
if menu == "Home":
    st.title("STUDENT PLACEMENT PREDICTION")
    st.markdown('<p class="subtitle">Predict. Prepare. Progress. Your future starts here.</p>', unsafe_allow_html=True)

    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("Welcome Screen")
        st.write("Minimal design. No images. Pure data-driven insights.")
        st.markdown('</div>', unsafe_allow_html=True)

    with col2:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("Quick Insight")
        st.write("Placement readiness tracker based on skills & performance.")
        st.markdown('</div>', unsafe_allow_html=True)

# ---------------- PLACEMENT ----------------
elif menu == "Placement":
    st.title("PLACEMENT INSIGHTS")
    st.markdown('<p class="subtitle">Understand your potential. Plan your next step.</p>', unsafe_allow_html=True)

    st.markdown("### Placement Prediction")
    st.progress(0.78)
    st.write("78% chance of getting placed")

    st.markdown("---")

    st.markdown("### Key Areas")
    st.write("- Data Structures")
    st.write("- Aptitude")
    st.write("- Communication")

# ---------------- DASHBOARD ----------------
elif menu == "Dashboard":
    st.title("CAREER DASHBOARD")
    st.markdown('<p class="subtitle">Track. Analyze. Improve.</p>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### Overall Progress")
        st.progress(0.68)
        st.write("68% completed")

    with col2:
        st.markdown("### Performance")
        st.write("Aptitude: 82%")
        st.write("Technical: 75%")
        st.write("Communication: 70%")
        st.write("Coding: 65%")

# ---------------- PROFILE ----------------
elif menu == "Profile":
    st.title("PROFILE")
    st.markdown('<p class="subtitle">Your placement journey summary</p>', unsafe_allow_html=True)

    st.write("Name: Student")
    st.write("Goal: Software/Data Placement")
    st.write("Status: Preparing")