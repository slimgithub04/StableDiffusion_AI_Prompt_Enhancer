import os
import torch
import uuid
import time
from typing import Optional, Dict, Any, Tuple
from diffusers import StableDiffusionPipeline, StableDiffusionImg2ImgPipeline, DPMSolverMultistepScheduler
from PIL import Image
import numpy as np

class StableDiffusionGenerator:
    def __init__(self):
        # Define model ID
        self.model_id = "runwayml/stable-diffusion-v1-5"
        self.device = "cuda" if torch.cuda.is_available() else "cpu"

        # Determine torch dtype and variant based on device
        torch_dtype = torch.float16 if self.device == "cuda" else torch.float32
        variant = "fp16" if self.device == "cuda" else None

        # Initialize the text-to-image pipeline
        self.txt2img_pipe = StableDiffusionPipeline.from_pretrained(
            self.model_id,
            torch_dtype=torch_dtype,
            use_safetensors=True,
            variant=variant
        )
        
        # Set scheduler for better quality/speed balance
        self.txt2img_pipe.scheduler = DPMSolverMultistepScheduler.from_config(
            self.txt2img_pipe.scheduler.config,
            algorithm_type="dpmsolver++",
            use_karras_sigmas=True
        )
        
        # Enable attention slicing for memory efficiency
        self.txt2img_pipe.enable_attention_slicing()
        
        # Try to use xformers if available for better memory efficiency
        try:
            self.txt2img_pipe.enable_xformers_memory_efficient_attention()
            print("Using xformers for memory-efficient attention")
        except Exception as e:
            print(f"Xformers not available, using default attention: {e}")
        
        # Enable sequential CPU offload if needed for very low VRAM
        if torch.cuda.is_available() and torch.cuda.get_device_properties(0).total_memory < 5 * 1024 * 1024 * 1024:  # Less than 5GB
            try:
                from accelerate import cpu_offload
                cpu_offload(self.txt2img_pipe, device=torch.device("cuda"))
                print("Enabled sequential CPU offload for low VRAM")
            except ImportError:
                print("Accelerate not available, running without CPU offload")
        
        # Move pipeline to GPU if available
        self.txt2img_pipe.to(self.device)
        
        # Initialize the image-to-image pipeline (will be loaded when needed)
        self.img2img_pipe = None
        
        # Create output directory
        os.makedirs("outputs", exist_ok=True)
    
    def _get_dimensions(self, output_type: str) -> Tuple[int, int]:
        """Get the dimensions based on the output type"""
        # For RTX 2050 with 4GB VRAM, we'll use 512x512 or 512x768 base dimensions
        # and provide guidance on upscaling
        if output_type == "instagram_square":
            return (512, 512)  # Base size for Instagram square (1:1)
        elif output_type == "instagram_vertical":
            return (512, 640)  # Base size for Instagram vertical (4:5)
        elif output_type == "pinterest":
            return (512, 768)  # Base size for Pinterest (2:3)
        elif output_type == "twitter":
            return (640, 360)  # Base size for Twitter/X (16:9)
        else:
            return (512, 512)  # Default
    
    def callback_dummy(self, step: int, timestep: int, latents: torch.FloatTensor) -> None:
        """Dummy callback that does nothing. Used when no callback is provided."""
        pass
    
    async def generate_image(
        self,
        prompt: str,
        negative_prompt: str = "blurry, low quality, distorted",
        steps: int = 30,
        guidance_scale: float = 7.5,
        seed: int = 42,
        height: Optional[int] = None,
        width: Optional[int] = None,
        output_type: str = "instagram_square",
        callback=None
    ) -> str:
        """Generate an image from a text prompt
        
        Args:
            prompt: The prompt to generate an image from
            negative_prompt: Negative prompt to guide the generation
            steps: Number of denoising steps
            guidance_scale: Guidance scale for text conditioning
            seed: Random seed for reproducibility
            height: Height of the generated image
            width: Width of the generated image
            output_type: Type of output (instagram_square, instagram_vertical, etc.)
            callback: Callback function that takes (step, total_steps, progress_percent)
        """
        try:
            # Set random seed for reproducibility
            if seed is not None:
                torch.manual_seed(seed)
                generator = torch.Generator(device=self.device).manual_seed(seed)
            else:
                generator = None
            
            # Initialize callback if not provided
            if callback is None:
                callback = self.callback_dummy
            
            # Get dimensions based on output type if not specified
            if height is None or width is None:
                width, height = self._get_dimensions(output_type)
            
            # Ensure parameters are the correct type
            steps = int(steps)
            guidance_scale = float(guidance_scale)
            height = int(height)
            width = int(width)
            
            # Generate the image
            start_time = time.time()
            
            # Create a callback function for the pipeline
            def progress_callback(pipe, step, timestep, callback_kwargs):
                progress = int((step + 1) / steps * 100)
                if asyncio.iscoroutinefunction(callback):
                    asyncio.create_task(callback(step, steps, progress))
                else:
                    callback(step, steps, progress)
                return callback_kwargs
            
            with torch.autocast(self.device):
                image = self.txt2img_pipe(
                    prompt=prompt,
                    negative_prompt=negative_prompt,
                    height=height,
                    width=width,
                    num_inference_steps=steps,
                    guidance_scale=guidance_scale,
                    generator=generator,
                    callback=progress_callback if callback else None,
                    callback_steps=1
                ).images[0]
            end_time = time.time()
            generation_time = end_time - start_time
            
            # Save the image
            output_filename = f"{uuid.uuid4()}.png"
            output_path = os.path.join("outputs", output_filename)
            image.save(output_path)
            
            return output_path, generation_time
        except Exception as e:
            print(f"Error generating image: {e}")
            raise
    
    async def image_to_image(
        self,
        input_image_path: str,
        prompt: str,
        negative_prompt: str = "blurry, low quality, distorted",
        strength: float = 0.8,
        steps: int = 30,
        guidance_scale: float = 7.5,
        seed: int = 42,
        output_type: str = "instagram_square"
    ) -> str:
        """Generate an image from an input image and a text prompt"""
        try:
            # Load the image-to-image pipeline if not already loaded
            if self.img2img_pipe is None:
                torch_dtype = torch.float16 if self.device == "cuda" else torch.float32
                variant = "fp16" if self.device == "cuda" else None
                self.img2img_pipe = StableDiffusionImg2ImgPipeline.from_pretrained(
                    self.model_id,
                    torch_dtype=torch_dtype,
                    use_safetensors=True,
                    variant=variant
                )
                
                # Set scheduler
                self.img2img_pipe.scheduler = DPMSolverMultistepScheduler.from_config(
                    self.img2img_pipe.scheduler.config,
                    algorithm_type="dpmsolver++",
                    use_karras_sigmas=True
                )
                
                # Enable optimizations
                self.img2img_pipe.enable_attention_slicing()
                try:
                    self.img2img_pipe.enable_xformers_memory_efficient_attention()
                except Exception:
                    pass
                
                self.img2img_pipe.to(self.device)
            
            # Set random seed for reproducibility
            if seed is not None:
                torch.manual_seed(seed)
                generator = torch.Generator(device=self.device).manual_seed(seed)
            else:
                generator = None
            
            # Load and preprocess the input image
            init_image = Image.open(input_image_path).convert("RGB")
            
            # Get dimensions based on output type
            width, height = self._get_dimensions(output_type)
            
            # Ensure parameters are the correct type
            steps = int(steps)
            guidance_scale = float(guidance_scale)
            strength = float(strength)
            
            # Resize the input image to match the target dimensions
            init_image = init_image.resize((width, height))
            
            # Generate the image
            start_time = time.time()
            with torch.autocast(self.device):
                image = self.img2img_pipe(
                    prompt=prompt,
                    negative_prompt=negative_prompt,
                    image=init_image,
                    strength=strength,
                    num_inference_steps=steps,
                    guidance_scale=guidance_scale,
                    generator=generator
                ).images[0]
            end_time = time.time()
            generation_time = end_time - start_time
            
            # Save the image
            output_filename = f"{uuid.uuid4()}.png"
            output_path = os.path.join("outputs", output_filename)
            image.save(output_path)
            
            return output_path, generation_time
        except Exception as e:
            print(f"Error processing image: {e}")
            raise
    
    def unload_from_gpu(self):
        """Unload models from GPU to free up memory"""
        if self.txt2img_pipe is not None:
            self.txt2img_pipe.to("cpu")
        if self.img2img_pipe is not None:
            self.img2img_pipe.to("cpu")
        torch.cuda.empty_cache()