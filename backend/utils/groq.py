import os
import json
import requests
from typing import Tuple
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get API key from environment variables
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
if not GROQ_API_KEY:
    print("Warning: GROQ_API_KEY not found in environment variables. Prompt enhancement will not work.")

# Groq API endpoint
GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"

# Model to use
MODEL = "meta-llama/llama-4-scout-17b-16e-instruct"

async def enhance_prompt(prompt: str) -> Tuple[str, str]:
    """Enhance a decoration prompt using Groq API
    
    Args:
        prompt: The original prompt (e.g., "baby shower bohème doré")
        
    Returns:
        Tuple of (enhanced_prompt, negative_prompt)
    """
    if not GROQ_API_KEY:
        raise ValueError("GROQ_API_KEY not found in environment variables")
    
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {GROQ_API_KEY}"
    }
    
    # Create the system prompt to guide the AI
    system_prompt = (
        "You are an expert in interior decoration and design. "
        "Your task is to enhance decoration prompts for an AI image generator (Stable Diffusion). "
        "For each prompt, provide two outputs: "
        "1. An enhanced positive prompt with detailed decoration elements, style, lighting, and quality descriptors. "
        "2. A negative prompt listing elements to avoid in the image. "
        "Format your response as a JSON object with 'enhanced_prompt' and 'negative_prompt' keys."
    )
    
    # Create the user prompt
    user_prompt = (
        f"Please enhance this decoration prompt: '{prompt}'. "
        f"Make it detailed and suitable for generating high-quality interior decoration images. "
        f"Include style elements, colors, lighting, and quality descriptors. "
        f"Format your response as a JSON with 'enhanced_prompt' and 'negative_prompt' keys."
    )
    
    # Create the request payload
    payload = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        "temperature": 0.7,
        "max_tokens": 500
    }
    
    try:
        # Make the API request
        response = requests.post(GROQ_API_URL, headers=headers, json=payload)
        response.raise_for_status()  # Raise an exception for HTTP errors
        
        # Parse the response
        result = response.json()
        content = result.get("choices", [{}])[0].get("message", {}).get("content", "")
        
        # Extract the JSON from the content
        try:
            # Try to parse the content as JSON directly
            json_data = json.loads(content)
        except json.JSONDecodeError:
            # If that fails, try to extract JSON from markdown code blocks
            import re
            json_match = re.search(r'```json\s*({.*?})\s*```', content, re.DOTALL)
            if json_match:
                json_data = json.loads(json_match.group(1))
            else:
                # If no JSON found, create a basic response
                enhanced_prompt = f"{prompt}, high quality, detailed, aesthetic, professional lighting"
                negative_prompt = "blurry, low quality, distorted, pixelated, low resolution"
                return enhanced_prompt, negative_prompt
        
        # Extract the enhanced prompt and negative prompt
        enhanced_prompt = json_data.get("enhanced_prompt", "")
        negative_prompt = json_data.get("negative_prompt", "blurry, low quality, distorted")
        
        return enhanced_prompt, negative_prompt
    
    except Exception as e:
        print(f"Error enhancing prompt: {e}")
        # Fallback to a basic enhancement
        enhanced_prompt = f"{prompt}, high quality, detailed, aesthetic, professional lighting"
        negative_prompt = "blurry, low quality, distorted, pixelated, low resolution"
        return enhanced_prompt, negative_prompt