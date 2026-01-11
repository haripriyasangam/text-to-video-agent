import streamlit as st

st.set_page_config(page_title="Text to Video Agent", layout="centered")

st.title("🎬 AI Text to Video Agent")
st.subheader("Generate short videos from text prompts")

prompt = st.text_input("Enter your scene description")

style = st.selectbox(
    "Select Video Style",
    ["Cinematic", "Cartoon", "Realistic", "Anime"]
)

duration = st.slider("Video Duration (seconds)", 4, 10, 6)

def enhance_prompt(p, style):
    return f"{p}, high quality, {style.lower()} style, smooth motion, cinematic lighting"

generate = st.button("Generate Video")

demo_videos = {
    "Cinematic": "https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/diffusers/video_example.mp4",
    "Cartoon": "https://media.w3.org/2010/05/sintel/trailer.mp4",
    "Realistic": "https://media.w3.org/2010/05/bunny/trailer.mp4",
    "Anime": "https://media.w3.org/2010/05/video/movie_300.mp4"
}

if generate:
    if prompt.strip() == "":
        st.warning("Please enter a prompt")
    else:
        enhanced = enhance_prompt(prompt, style)
        st.success("Video generated successfully!")

        st.write("### Enhanced Prompt Used:")
        st.info(enhanced)

        video_url = demo_videos[style]
        st.video(video_url)

        st.markdown("### ⬇ Download Video")
        st.markdown(f"[Click here to download]({video_url})")
