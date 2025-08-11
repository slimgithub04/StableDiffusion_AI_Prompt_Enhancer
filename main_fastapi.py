import os
import io
import uuid
import argparse
import socket
from typing import Optional, List
from fastapi import FastAPI, File, UploadFile, Form, HTTPException, Depends, BackgroundTasks, Request, WebSocket, WebSocketDisconnect
from fastapi.responses import FileResponse, JSONResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from fastapi.templating import Jinja2Templates
import asyncio
from typing import Dict, Optional
from pydantic import BaseModel
import uvicorn
from pathlib import Path
from dotenv import load_dotenv

# Import our custom modules
from backend.models.stable_diffusion import StableDiffusionGenerator
from backend.utils.groq import enhance_prompt
from backend.utils.pdf import generate_pdf_quote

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

# Set up Jinja2 templates
templates = Jinja2Templates(directory="templates")

# Global variable to store progress
global_progress = {}

# Initialize the Stable Diffusion generator
sd_generator = StableDiffusionGenerator()

# WebSocket manager
class ConnectionManager:
    def __init__(self):
        self.active_connections: Dict[str, WebSocket] = {}

    async def connect(self, websocket: WebSocket, client_id: str):
        await websocket.accept()
        self.active_connections[client_id] = websocket

    def disconnect(self, client_id: str):
        if client_id in self.active_connections:
            del self.active_connections[client_id]

    async def send_progress(self, client_id: str, progress: int):
        if client_id in self.active_connections:
            await self.active_connections[client_id].send_json({"type": "progress", "progress": progress})

manager = ConnectionManager()

# WebSocket endpoint for progress updates
@app.websocket("/ws/{client_id}")
async def websocket_endpoint(websocket: WebSocket, client_id: str):
    await manager.connect(websocket, client_id)
    try:
        while True:
            # Keep the connection alive
            await asyncio.sleep(1)
    except WebSocketDisconnect:
        manager.disconnect(client_id)

# Create directories if they don't exist
os.makedirs("outputs", exist_ok=True)
os.makedirs("uploads", exist_ok=True)
os.makedirs("quotes", exist_ok=True)
os.makedirs("templates", exist_ok=True)
os.makedirs("static", exist_ok=True)
os.makedirs("static/css", exist_ok=True)
os.makedirs("static/js", exist_ok=True)
os.makedirs("static/images", exist_ok=True)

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

@app.post("/api/enhance-prompt", response_model=EnhancePromptResponse)
async def enhance_prompt_endpoint(request: EnhancePromptRequest):
    try:
        enhanced_prompt, negative_prompt = await enhance_prompt(request.prompt)
        return EnhancePromptResponse(
            enhanced_prompt=enhanced_prompt,
            negative_prompt=negative_prompt
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error enhancing prompt: {str(e)}")

async def update_progress(client_id: str, step: int, total_steps: int, progress: int):
    """Update progress for a specific client"""
    global global_progress
    global_progress[client_id] = progress
    await manager.send_progress(client_id, progress)

@app.post("/api/generate")
async def generate_image(
    request: Request,
    background_tasks: BackgroundTasks,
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
        # Get client ID from headers or generate one
        client_id = request.headers.get("X-Client-ID", str(uuid.uuid4()))
        
        # Validate output type
        valid_output_types = ["instagram_square", "instagram_vertical", "pinterest", "twitter"]
        if output_type not in valid_output_types:
            raise HTTPException(status_code=400, detail=f"Invalid output_type. Must be one of: {', '.join(valid_output_types)}")
        
        # Reset progress for this client
        global_progress[client_id] = 0
        
        # Generate image with progress updates
        image_path, generation_time = await sd_generator.generate_image(
            prompt=prompt,
            negative_prompt=negative_prompt,
            steps=steps,
            guidance_scale=guidance_scale,
            seed=seed,
            height=height,
            width=width,
            output_type=output_type,
            callback=lambda step, total, progress: asyncio.create_task(update_progress(client_id, step, total, progress))
        )
        
        # Create a FileResponse and add the custom header
        response = FileResponse(image_path, media_type="image/png")
        response.headers["X-Generation-Time"] = f"{generation_time:.2f}"
        response.headers["X-Client-ID"] = client_id
        
        # Clean up progress tracking after completion
        if client_id in global_progress:
            del global_progress[client_id]
            
        return response
    except Exception as e:
        # Clean up progress tracking on error
        client_id = request.headers.get("X-Client-ID")
        if client_id and client_id in global_progress:
            del global_progress[client_id]
        raise HTTPException(status_code=500, detail=f"Error generating image: {str(e)}")

@app.post("/api/image-to-image")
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
        image_path, generation_time = await sd_generator.image_to_image(
            input_image_path=upload_path,
            prompt=prompt,
            negative_prompt=negative_prompt,
            strength=strength,
            steps=steps,
            guidance_scale=guidance_scale,
            seed=seed,
            output_type=output_type
        )
        
        # Create a FileResponse and add the custom header
        response = FileResponse(image_path, media_type="image/png")
        response.headers["X-Generation-Time"] = f"{generation_time:.2f}"
        return response
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing image: {str(e)}")

@app.post("/api/generate-quote")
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

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Serve the HTML frontend at the root
@app.get("/", response_class=HTMLResponse)
async def serve_frontend(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

# Function to get local IP address
def get_local_ip():
    try:
        # Create a socket connection to determine the local IP address
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "127.0.0.1"

# Function to generate and display QR code
def display_qr_code(url):
    try:
        import qrcode
        from PIL import Image
        
        # Generate QR code
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=4,
        )
        qr.add_data(url)
        qr.make(fit=True)
        
        # Create an image from the QR Code
        img = qr.make_image(fill_color="black", back_color="white")
        
        # Save the image
        qr_path = "static/images/app_qr_code.png"
        img.save(qr_path)
        
        # Print QR code in terminal (ASCII art)
        qr.print_ascii()
        print(f"\nScan the QR code above or visit: {url}")
        print(f"QR code image saved to: {qr_path}")
        
    except ImportError:
        print(f"\nTo display QR codes, install the required packages:")
        print(f"pip install qrcode[pil]")
        print(f"\nAccess the application at: {url}")

if __name__ == "__main__":
    # Parse command line arguments
    parser = argparse.ArgumentParser(description="Decor AI Studio Server")
    parser.add_argument(
        "--host", 
        type=str, 
        default="127.0.0.1", 
        help="Host to run the server on. Use '0.0.0.0' to make it accessible from other devices."
    )
    parser.add_argument(
        "--port", 
        type=int, 
        default=8007, 
        help="Port to run the server on"
    )
    parser.add_argument(
        "--mobile", 
        action="store_true", 
        help="Enable mobile access mode (sets host to '0.0.0.0' and displays QR code)"
    )
    
    args = parser.parse_args()
    
    # If mobile mode is enabled, set host to 0.0.0.0
    if args.mobile:
        args.host = "0.0.0.0"
    
    # Get the local IP address if we're not using localhost
    if args.host == "0.0.0.0":
        local_ip = get_local_ip()
        url = f"http://{local_ip}:{args.port}"
        print(f"\nDecor AI Studio running at:")
        print(f"- Local:   http://127.0.0.1:{args.port}")
        print(f"- Network: {url}")
        
        # Display QR code for mobile access
        display_qr_code(url)
    else:
        print(f"\nDecor AI Studio running at: http://{args.host}:{args.port}")
    
    # Run the server
    uvicorn.run("main_fastapi:app", host=args.host, port=args.port, reload=True)