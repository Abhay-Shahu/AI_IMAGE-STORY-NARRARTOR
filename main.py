import streamlit as st
from PIL import Image
from story_genrator import generate_story_from_images,narrate_story
st.markdown("Upload atleast 10 images for story generation. ")


with st.sidebar:  #"help for browsing data"
     st.header("CONTROLLER")
     uploaded_files = st.file_uploader("Upload images",
     type = ["png","jpg","jpeg"],
     accept_multiple_files = True)
     #TYPES TO STORY
     story_style = st.selectbox("Choose a story style",(
        "Comedy", "Thriller", "Fairy Tale", "Sci-Fi", "Mystery", "Adventure", "Morale"
    ))
     #button to generate content
     control_button= st.button("Generate a story")

if control_button:
    if not uploaded_files:
        st.warning("Please add images")
    elif len(uploaded_files)>10:
        st.warning("Maximum number of images reached")
    else:
        with st.spinner("The AI is writing  and narrating your story..... This may take few moments."):
            try:
                pil_images = [Image.open(uploaded_file) for uploaded_file in uploaded_files]
                st.subheader("Your visual Inspiration:")
                image_columns= st.columns(len(pil_images))
                for i, image in enumerate(pil_images):
                    with image_columns[i]:
                        st.image(image, use_container_width=True)
                        generate_story = generate_story_from_images(pil_images, story_style)
                    if "Error" in generate_story or "failed" in generate_story or "API key" in generate_story:
                        st.error(generate_story)
                    else:
                        st.subheader(f"Your {story_style} story: ")
                        st.success(generate_story)
                        st.subheader("Listen to your Story:")
                        audio_file = narrate_story(generate_story)
                        if audio_file:
                            st.audio(audio_file, format="audio/mp3")
            except Exception as e:
                st.error(f"An application  error occurred {e}")




