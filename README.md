# Decor AI Studio

## AI-Powered Interior Design Visualization

Decor AI Studio is a cutting-edge application that leverages multiple AI technologies to transform simple text descriptions into stunning interior design visualizations. Perfect for interior designers, decorators, and social media content creators who need high-quality design mockups quickly.

### 🎨 Key AI Features

- **Intelligent Prompt Enhancement**: Transforms basic design concepts into detailed, professional prompts using Groq's LLaMA-4 model
- **High-Quality Image Generation**: Creates photorealistic interior designs using Stable Diffusion v1.5
- **Multi-Format Output**: Optimized for various social media platforms and client presentations
- **PDF Quote Generation**: Automatically creates professional client quotes with generated images

## Prerequisites

### 1. Install Node.js and npm

To build the frontend, you need to install Node.js and npm (Node Package Manager). Follow these steps:

#### For Windows:

1. **Download the installer**:
   - Visit the [Node.js official website](https://nodejs.org/)
   - Download the LTS (Long Term Support) version for Windows

2. **Run the installer**:
   - Open the downloaded .msi file
   - Follow the installation wizard instructions
   - Make sure to check the option to automatically install necessary tools (including npm)

3. **Verify installation**:
   - Open Command Prompt or PowerShell
   - Run the following commands to verify installation:
     ```
     node -v
     npm -v
     ```
   - Both commands should display version numbers if installation was successful

### 2. Create a .env file with your GROQ API key

The application requires a GROQ API key for the prompt enhancement feature. Follow these steps to set it up:

1. **Get a GROQ API key**:
   - Visit [Groq's website](https://console.groq.com/) and sign up for an account
   - Navigate to the API section in your account dashboard
   - Generate a new API key and copy it

2. **Create the .env file**:
   - Navigate to the backend directory of the project
   - Copy the `.env.example` file to a new file named `.env`
   - Replace the example API key with your actual API key
   - Save the file

   ```
   cp backend/.env.example backend/.env
   # Then edit the .env file with your text editor
   ```

## Running the Application

Once you have installed Node.js and created the .env file, you can run the application with a single command:

```
python main.py
```

This script will:
1. Check if the frontend needs to be built
2. Build it if necessary (installing npm dependencies and running the build process)
3. Install backend dependencies if needed
4. Start the backend server

The application will be available at http://localhost:8000

## Troubleshooting

### Node.js or npm not recognized

If you encounter an error saying 'node' or 'npm' is not recognized:

1. Make sure Node.js is properly installed
2. Check if the Node.js installation directory is in your system PATH
3. Try restarting your computer to apply PATH changes

### GROQ API key issues

If you encounter errors related to the GROQ API key:

1. Verify that the .env file exists in the backend directory
2. Check that the file contains the correct format: `GROQ_API_KEY=your_key_here`
3. Make sure there are no spaces around the equals sign
4. Confirm your API key is valid by testing it with a simple API call

## AI Technology Deep Dive

### Prompt Enhancement with Groq LLaMA-4

The application uses Groq's implementation of Meta's LLaMA-4 Scout model to transform simple user inputs into detailed, professional prompts:

```
User input: "baby shower bohème doré"

Enhanced prompt: "A luxurious bohemian-style baby shower decoration with gold accents, featuring macramé wall hangings, plush floor cushions, dried pampas grass arrangements, gold geometric terrariums, soft ambient lighting with string lights, wooden elements, and a dessert table with gold-rimmed dishware. The scene has a warm, inviting atmosphere with soft neutral colors complemented by gold metallic touches."

Negative prompt: "Cluttered, dark, overly saturated colors, plastic decorations, harsh lighting, blurry, distorted proportions, unrealistic shadows, overly bright, cartoon-like, pixelated."
```

### Image Generation with Stable Diffusion

The enhanced prompt is then processed by Stable Diffusion v1.5 with optimized parameters:

- **Scheduler**: DPMSolverMultistepScheduler with Karras sigmas for better quality/speed balance
- **Memory Optimization**: Attention slicing and xformers for efficient processing
- **Format Optimization**: Automatically adjusts dimensions based on target platform (Instagram, Pinterest, etc.)

### Technical Implementation

- **Frontend**: Vue.js with Tailwind CSS for a responsive, modern UI
- **Backend**: FastAPI with WebSocket support for real-time generation progress updates
- **Storage**: Generated images in `outputs/`, uploaded reference images in `uploads/`, and PDF quotes in `quotes/`
- **Performance**: Automatic GPU/CPU detection with optimizations for low VRAM scenarios

## AI Workflow

```
┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐
│                 │     │                 │     │                 │
│  User Input     │────▶│  Groq LLaMA-4   │────▶│  Enhanced       │
│  Simple Prompt  │     │  Prompt         │     │  Detailed       │
│                 │     │  Enhancement    │     │  Prompt         │
└─────────────────┘     └─────────────────┘     └────────┬────────┘
                                                         │
                                                         ▼
┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐
│                 │     │                 │     │                 │
│  Final Output   │◀────│  Post-          │◀────│  Stable         │
│  • Images       │     │  Processing     │     │  Diffusion      │
│  • PDF Quotes   │     │                 │     │  v1.5           │
└─────────────────┘     └─────────────────┘     └─────────────────┘
```

## Project Structure

```
├── backend/               # Backend Python code
│   ├── models/            # AI models implementation
│   │   └── stable_diffusion.py  # Stable Diffusion implementation
│   ├── utils/             # Utility functions
│   │   ├── groq.py        # LLaMA-4 prompt enhancement
│   │   └── pdf.py         # PDF quote generation
│   ├── requirements.txt   # Python dependencies
│   └── .env.example       # Example environment variables
├── frontend/              # Vue.js frontend
│   ├── src/               # Source code
│   └── package.json       # Node.js dependencies
├── static/                # Built frontend assets
├── templates/             # HTML templates
├── main.py               # Main application launcher
└── main_fastapi.py       # FastAPI server implementation
```

## AI-Powered Use Cases

### For Interior Designers
- **Client Presentations**: Generate multiple design concepts in minutes instead of hours
- **Mood Boards**: Create cohesive design mood boards with consistent styling
- **Concept Testing**: Quickly test different color schemes and decoration styles

### For Event Planners
- **Event Visualization**: Show clients how their event space will look before any setup
- **Theme Development**: Explore various themed decoration options efficiently
- **Budget Planning**: Generate different design tiers based on budget constraints

### For Social Media Content
- **Platform-Optimized Images**: Generate images in the perfect dimensions for each platform
- **Consistent Branding**: Maintain visual consistency across all generated content
- **Rapid Content Creation**: Create multiple high-quality posts in minutes

## Benefits of AI Enhancement

- **Time Efficiency**: Reduce design visualization time from hours to minutes
- **Creative Expansion**: Get detailed suggestions that might not have been considered
- **Technical Quality**: Generate professional-quality images without advanced design skills
- **Consistency**: Maintain a consistent style across all generated images
- **Iteration Speed**: Quickly refine designs based on feedback

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Project Limitations and Gaps

While Decor AI Studio offers powerful AI-driven interior design visualization, there are several limitations and gaps in the current implementation that present opportunities for improvement:

### Technical Limitations

- **Error Handling and Recovery**: Limited robust error handling for API failures, network issues, or model loading problems
- **Memory Management**: Basic memory optimization techniques implemented, but no dynamic resource allocation based on available system resources
- **Scalability Concerns**: No load balancing or queue management for handling multiple concurrent requests
- **Limited Model Variety**: Currently only uses Stable Diffusion v1.5, without options for newer or specialized models
- **Fixed Output Formats**: Predefined output formats without custom dimension support

### User Experience Gaps

- **Limited Feedback Loop**: No mechanism for users to provide feedback on generated images for system improvement
- **Basic Progress Tracking**: Simple progress percentage without estimated time remaining or detailed status updates
- **No Image History**: No persistent storage or retrieval system for previously generated images
- **Limited Customization**: Fixed generation parameters with minimal user-adjustable settings
- **No Mobile-Optimized Interface**: While accessible on mobile, the interface is not fully optimized for small screens

### AI Capability Gaps

- **No Fine-Tuning**: No capability to fine-tune models on specific interior design styles or brand aesthetics
- **Limited Context Understanding**: Prompt enhancement doesn't consider user history or preferences
- **No Multi-Modal Input**: Cannot process mixed inputs like text + reference images + sketches
- **No Iterative Refinement**: No built-in workflow for iterative image improvement based on feedback
- **Limited Semantic Understanding**: No capability to understand spatial relationships or room functionality

### Business and Integration Gaps

- **No Authentication System**: No user accounts, roles, or permissions management
- **Limited Analytics**: No tracking of usage patterns, popular prompts, or generation statistics
- **No API Documentation**: No formal API documentation for third-party integration
- **No Collaboration Features**: No sharing or collaborative editing capabilities
- **No Export Options**: Limited export formats and no integration with design software

## Future AI Enhancements

### Near-Term Improvements

- **Style Transfer**: Upload reference images to influence the generated design style
- **Room Layout Recognition**: Automatically detect and enhance existing room layouts
- **3D View Generation**: Create multiple perspective views of the same design
- **Material and Texture Recommendations**: AI-powered suggestions for materials and textures
- **Cost Estimation**: Automatic estimation of decoration costs based on generated designs

### Long-Term Vision

- **Multi-Modal Generation**: Combine text, images, and sketches as input for more precise results
- **Personalized Style Profiles**: Learn user preferences over time to tailor suggestions
- **Real-Time Collaboration**: Allow multiple users to collaborate on design projects
- **AR Integration**: View generated designs in real spaces using augmented reality
- **Design Automation**: Full automation of interior design processes with minimal human input
- **Semantic Room Understanding**: AI that understands room functions, traffic flow, and spatial relationships
- **Integration Ecosystem**: APIs and plugins for popular design and project management software

## License

This project is licensed under the MIT License - see the LICENSE file for details.