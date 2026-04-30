import streamlit as st
from huggingface_hub import InferenceClient
from PIL import Image
import os
from dotenv import load_dotenv

# Load API key
load_dotenv()
API_KEY = os.getenv("HUGGINGFACE_API_KEY")
print(f"DEBUG: My API Key is: {API_KEY}") 


client = InferenceClient(
    model="stabilityai/stable-diffusion-xl-base-1.0", 
    token=API_KEY
)

st.set_page_config(page_title="AI Text to Image Generator")

st.title(" AI Text to Image Generator (Stable Version)")
st.write("Generate images using Hugging Face Stable Diffusion.")

prompt = st.text_input("Enter your image prompt:")

if st.button("Generate Image"):

    if prompt == "":
        st.warning("Please enter a prompt first.")
    else:
        with st.spinner("Generating image..."):

            try:
              
               image = client.text_to_image(prompt)
               st.image(image, caption="Generated Image")


            except Exception as e:
                st.error(f"Error: {e}")