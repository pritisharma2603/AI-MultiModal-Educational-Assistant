# import os 
# from openai import OpenAI
# from dotenv import load_dotenv

# load_dotenv()
# client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# image generation using 

import streamlit as st
import torch

from diffusers import DPMSolverMultistepScheduler , StableDiffusionPipeline
def load_model():
    pipe = StableDiffusionPipeline.from_pretrained(
        "runwayml/stable-diffusion-v1-5",
        torch_dtype=torch.float32
    )

    
    pipe.scheduler = DPMSolverMultistepScheduler.from_config(
        pipe.scheduler.config
    )

    pipe = pipe.to("cpu")  # use "cuda" if available
    pipe.safety_checker = None  # optional but speeds up

    return pipe
pipe = load_model()

def generate_educational_image(topic: str):
    prompt = (
        f"educational diagram of {topic}, "
        "clean layout, flat colors, "
        "textbook style, scientific illustration, "
        "white background, no people, no logos"
    )

    with torch.no_grad():
        image = pipe(
            prompt,
            num_inference_steps=15,
            guidance_scale=7.0
        ).images[0]

    return image
     
     
     
     
     
     
     
     
     
     
     
    #  prompt = f"""
    #  create a clean, educational diagram to explain {topic}.
    #  The Image should : 
    #  - Be Suitable for a school or college textbook
    #  - Use Simple colors
    #  - Include clear labels
    #  - Avoid Artistic or abstract styles
    #  - Focus on explaning the concept visually
    #  """
     # Pollinations expects URL-safe prompts
     # Keep prompt SHORT and URL-safe
    
 
 
 
 
    #  print(generate_educational_image("photosynthesis process in plants"))
    #  response = client.images.generate(
    #      model = "gpt-image-1",
    #      prompt= prompt,
    #      size = "1024x1024"
         
    #  )
    #  return response.data[0].url
    
    