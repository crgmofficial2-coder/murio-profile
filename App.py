
import streamlit as st

st.set_page_config(
    page_title="Murio | Personal Profile",
    page_icon="✦",
    layout="wide"
)

# THEME
st.markdown("""
<style>
.stApp {
    background-color: #171615;
    color: #F4F0E9;
}

.block-container {
    max-width: 1000px;
    padding-top: 3rem;
}

h1, h2, h3 {
    color: #F4F0E9;
}

p {
    color: #D0CCC5;
}

.accent {
    color: #E34B5B;
}

.subtitle {
    color: #42BDB4;
    letter-spacing: 2px;
    font-size: 13px;
}

.profile-card {
    background-color: #292725;
    padding: 25px;
    border-radius: 12px;
    border: 1px solid #403C38;
    margin-bottom: 15px;
}

a {
    color: #E98B50 !important;
}
</style>
""", unsafe_allow_html=True)

# HEADER
st.markdown(
    '<p class="subtitle">MURIO.C | PERSONAL PORTFOLIO</p>',
    unsafe_allow_html=True
)

st.divider()

# PROFILE
col1, col2 = st.columns([1, 2])

with col1:
    st.image("Profile.jpg", width=220)

with col2:
    st.markdown("# HELLO, I'M CAESAR.")
    st.markdown("### Mechanical Engineering Student")
    st.markdown(
        '<p class="subtitle">BSME 2A | ASPIRING ENGINEER</p>',
        unsafe_allow_html=True
    )
    st.write(
        "Welcome to my personal website. "
        "This is where I introduce myself, "
        "showcase my interests, and share my projects."
    )

st.divider()

# ABOUT ME
st.markdown("## 01 / ABOUT ME")

st.markdown("""
<div class="profile-card">

<h2>THE PERSON BEHIND THE PROJECTS.</h2>

<p>
I'm <b>Caesar Rian G. Murio</b>, a Mechanical Engineering
student with an interest in engineering, technology,
and programming.
</p>

<p>
I believe in continuous learning, exploring new ideas,
and understanding how things work. My interests extend
beyond the classroom, from mechanical systems to
software development and creative problem-solving.
</p>

<p>
This website serves as my personal space to document
my journey, showcase my projects, and share what I
create along the way.
</p>

<br>

<span style="color:#E34B5B; letter-spacing:2px;">
ALWAYS LEARNING. ALWAYS BUILDING.
</span>

</div>
""", unsafe_allow_html=True)

# INTERESTS
st.markdown("## 02 / MY INTERESTS")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("### ⚙️ Engineering")
    st.write("Mechanical systems and technology.")

with col2:
    st.markdown("### 💻 Programming")
    st.write("Python and web development.")

with col3:
    st.markdown("### 🚀 Learning")
    st.write("New skills and creative projects.")

# PROJECTS
st.markdown("## 03 / MY PROJECTS")

st.markdown("""
<div class="profile-card">
<h3>ARE YOU HUMAN?</h3>
<p>An interactive questionnaire website created using Python and Streamlit.</p>
<a href="https://murio-c.streamlit.app/" target="_blank">
Visit My Website ↗
</a>
</div>
""", unsafe_allow_html=True)

# FOOTER
st.divider()

st.markdown(
    '<p class="subtitle" style="text-align:center;">'
    'BUILT WITH PYTHON · STREAMLIT · GITHUB'
    '</p>',
    unsafe_allow_html=True
)
