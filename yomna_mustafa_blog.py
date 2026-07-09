import streamlit as st
from pathlib import Path

st.set_page_config(page_title="Yomna's Data Science Blog", page_icon="📊", layout="wide")

if "theme" not in st.session_state:
    st.session_state.theme = "dark"

if st.sidebar.toggle("Dark mode", value=(st.session_state.theme == "dark")):
    st.session_state.theme = "dark"
else:
    st.session_state.theme = "light"

if st.session_state.theme == "dark":
    st.markdown(
        """
        <style>
        .stApp { background-color: #0f172a; color: #f8fafc; }
        .block-container { padding-top: 2rem; }
        </style>
        """,
        unsafe_allow_html=True,
    )
else:
    st.markdown(
        """
        <style>
        .stApp { background-color: #f8fafc; color: #0f172a; }
        .block-container { padding-top: 2rem; }
        </style>
        """,
        unsafe_allow_html=True,
    )

images_dir = Path(__file__).parent / "images"
pictures_dir = Path(__file__).parent / "pictures"

st.sidebar.image(str(images_dir / "hero.svg"), use_container_width=True)
st.sidebar.title("Yomna Mustafa")
st.sidebar.caption("Data Scientist • ML Enthusiast • AI Blogger")
st.sidebar.markdown("---")
st.sidebar.write("Explore my blog through dedicated article pages.")

st.title("📘 Yomna's Personal Blog")
st.subheader("Sharing ideas about data science, machine learning, and real-world AI")
st.write("This blog now uses dedicated article pages so each topic has its own full reading experience.")

col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("Focus", "Data Science")
with col2:
    st.metric("Interest", "Machine Learning")
with col3:
    st.metric("Tools", "Python • Streamlit")
with col4:
    st.metric("Goal", "Practical Learning")

st.markdown("---")
st.header("Featured Articles")

articles = [
    {
        "title": "Data Science Essentials",
        "tag": "Beginner",
        "summary": "A beginner-friendly introduction to data cleaning, visualization, and analysis.",
        "page": "pages/02_data_science_essentials.py",
        "image": str(pictures_dir / "decisions model.png"),
    },
    {
        "title": "Machine Learning Basics",
        "tag": "ML",
        "summary": "Understand the main building blocks of supervised learning and model evaluation.",
        "page": "pages/03_machine_learning_basics.py",
        "image": str(pictures_dir / "machine learning.jpg"),
    },
    {
        "title": "Deep Learning with Python",
        "tag": "Deep Learning",
        "summary": "Explore the foundations of neural networks and modern deep learning.",
        "page": "pages/04_deep_learning.py",
        "image": str(pictures_dir / "computer-programming.jpg"),
    },
    {
        "title": "AI Ethics and Responsible Models",
        "tag": "Ethics",
        "summary": "Learn why responsible AI design matters for real-world applications.",
        "page": "pages/05_ai_ethics.py",
        "image": str(pictures_dir / "figma.jpg"),
    },
    {
        "title": "Natural Language Processing",
        "tag": "NLP",
        "summary": "Discover how text data is transformed into insights with modern NLP techniques.",
        "page": "pages/06_nlp.py",
        "image": str(pictures_dir / "develping.bmp"),
    },
    {
        "title": "Computer Vision Projects",
        "tag": "CV",
        "summary": "Explore image classification, object detection, and visual AI projects.",
        "page": "pages/07_computer_vision.py",
        "image": str(pictures_dir / "image classification.png"),
    },
    {
        "title": "Model Deployment",
        "tag": "Deployment",
        "summary": "See how machine learning models are wrapped into apps and deployed for users.",
        "page": "pages/08_model_deployment.py",
        "image": str(pictures_dir / "develping.bmp"),
    },
]

for article in articles:
    with st.expander(article["title"], expanded=False):
        col_left, col_right = st.columns([1, 2])
        with col_left:
            st.image(article["image"], use_container_width=True)
        with col_right:
            st.caption(article["tag"])
            st.write(article["summary"])
            if st.button(f"Read {article['title']}", key=f"read_{article['title']}"):
                st.switch_page(article["page"])

st.markdown("---")
st.header("Photo Gallery")
gallery_images = [
    str(pictures_dir / "decisions model.png"),
    str(pictures_dir / "machine learning.jpg"),
    str(pictures_dir / "computer-programming.jpg"),
]
cols = st.columns(3)
for col, image in zip(cols, gallery_images):
    with col:
        st.image(image, use_container_width=True)

