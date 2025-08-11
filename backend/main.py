import os
import io
import uuid
from typing import Optional, List
from fastapi import FastAPI, File, UploadFile, Form, HTTPException, Depends, BackgroundTasks
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uvicorn
from pathlib import Path
from dotenv import load_dotenv

# Import our custom modules
from models.stable_diffusion import StableDiffusionGenerator
from utils.groq import enhance_prompt
from utils.pdf import generate_pdf_quote

# Load environment variables
load_dotenv()

# Initialize FastAPI app
app = FastAPI(
    title="Decor AI Studio",
    description="Generate decorative images using Stable Diffusion for social media and client quotes",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize the Stable Diffusion generator
sd_generator = StableDiffusionGenerator()

# Create directories if they don't exist
os.makedirs("outputs", exist_ok=True)
os.makedirs("uploads", exist_ok=True)
os.makedirs("quotes", exist_ok=True)

# Define request and response models
class EnhancePromptRequest(BaseModel):
    prompt: str

class EnhancePromptResponse(BaseModel):
    enhanced_prompt: str
    negative_prompt: str

class GenerateImageRequest(BaseModel):
    prompt: str
    negative_prompt: str = "blurry, low quality, distorted"
    steps: int = 30
    guidance_scale: float = 7.5
    seed: int = 42
    height: int = 512
    width: int = 512
    output_type: str = "instagram_square"  # Options: instagram_square, instagram_vertical, pinterest, twitter

# Define API routes
@app.get("/health")
async def health_check():
    return {"status": "healthy"}

@app.post("/enhance-prompt", response_model=EnhancePromptResponse)
async def enhance_prompt_endpoint(request: EnhancePromptRequest):
    try:
        enhanced_prompt, negative_prompt = await enhance_prompt(request.prompt)
        return EnhancePromptResponse(
            enhanced_prompt=enhanced_prompt,
            negative_prompt=negative_prompt
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error enhancing prompt: {str(e)}")

@app.post("/generate")
async def generate_image(
    prompt: str = Form(...),
    negative_prompt: str = Form("blurry, low quality, distorted"),
    steps: int = Form(30),
    guidance_scale: float = Form(7.5),
    seed: int = Form(42),
    height: int = Form(512),
    width: int = Form(512),
    output_type: str = Form("instagram_square")
):
    try:
        # Validate output type
        valid_output_types = ["instagram_square", "instagram_vertical", "pinterest", "twitter"]
        if output_type not in valid_output_types:
            raise HTTPException(status_code=400, detail=f"Invalid output_type. Must be one of: {', '.join(valid_output_types)}")
        
        # Generate image
        image_path = await sd_generator.generate_image(
            prompt=prompt,
            negative_prompt=negative_prompt,
            steps=steps,
            guidance_scale=guidance_scale,
            seed=seed,
            height=height,
            width=width,
            output_type=output_type
        )
        
        return FileResponse(image_path, media_type="image/png")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating image: {str(e)}")

@app.post("/image-to-image")
async def image_to_image(
    file: UploadFile = File(...),
    prompt: str = Form(...),
    negative_prompt: str = Form("blurry, low quality, distorted"),
    strength: float = Form(0.8),
    steps: int = Form(30),
    guidance_scale: float = Form(7.5),
    seed: int = Form(42),
    output_type: str = Form("instagram_square")
):
    try:
        # Save uploaded file
        file_extension = file.filename.split(".")[-1].lower()
        if file_extension not in ["jpg", "jpeg", "png"]:
            raise HTTPException(status_code=400, detail="Only JPG and PNG files are supported")
        
        # Create a unique filename
        unique_filename = f"{uuid.uuid4()}.{file_extension}"
        upload_path = os.path.join("uploads", unique_filename)
        
        # Save the uploaded file
        with open(upload_path, "wb") as buffer:
            buffer.write(await file.read())
        
        # Process image-to-image
        image_path = await sd_generator.image_to_image(
            input_image_path=upload_path,
            prompt=prompt,
            negative_prompt=negative_prompt,
            strength=strength,
            steps=steps,
            guidance_scale=guidance_scale,
            seed=seed,
            output_type=output_type
        )
        
        return FileResponse(image_path, media_type="image/png")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing image: {str(e)}")

@app.post("/generate-quote")
async def generate_quote(
    prompt: str = Form(...),
    image_path: str = Form(...)
):
    try:
        # Validate that the image exists
        if not os.path.exists(image_path):
            raise HTTPException(status_code=400, detail="Image not found")
        
        # Generate PDF quote
        pdf_path = generate_pdf_quote(prompt, image_path)
        
        return FileResponse(pdf_path, media_type="application/pdf")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating quote: {str(e)}")

# Mount static files for the frontend
app.mount("/static", StaticFiles(directory="../static"), name="static")

# Serve the Vue.js frontend at the root
@app.get("/")
async def serve_frontend():
    return FileResponse("../static/index.html")

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)