import streamlit as st

# Page config
st.set_page_config(
    page_title="Text to Video Agent",
    layout="centered"
)

# Title
st.title("🎬 AI Text to Video Agent")
st.write("Generate short videos from text prompts (MVP Prototype)")

# -------- USER INPUTS --------
prompt = st.text_input("Enter your scene description")

style = st.selectbox(
    "Select Video Style",
    ["Cinematic", "Cartoon", "Realistic", "Anime"]
)

duration = st.slider(
    "Video Duration (seconds)",
    min_value=4,
    max_value=10,
    value=6
)

# -------- PROMPT ENHANCEMENT FUNCTION --------
def enhance_prompt(p, style):
    return f"{p}, high quality, {style.lower()} style, smooth motion, cinematic lighting"

# -------- DEMO VIDEO LINKS --------
demo_videos = {
    "Cinematic": "https://samplelib.com/lib/preview/mp4/sample-5s.mp4",
    "Cartoon": "https://samplelib.com/lib/preview/mp4/sample-10s.mp4",
    "Realistic": "https://samplelib.com/lib/preview/mp4/sample-15s.mp4",
    "Anime": "https://samplelib.com/lib/preview/mp4/sample-20s.mp4"
}

# -------- GENERATE BUTTON --------
generate = st.button("Generate Video")

# -------- OUTPUT --------
if generate:
    if prompt.strip() == "":
        st.warning("⚠️ Please enter a prompt")
    else:
        enhanced_prompt = enhance_prompt(prompt, style)

        st.success("✅ Video generated successfully!")

        st.write("### Enhanced Prompt Used:")
        st.info(enhanced_prompt)

        st.write("### Generated Video Preview:")
        st.video(demo_videos[style])

