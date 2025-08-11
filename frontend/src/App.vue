<template>
  <div class="min-h-screen bg-gradient-to-br from-gray-900 to-gray-800 text-white">
    <div class="container mx-auto px-4 py-8">
      <!-- Header -->
      <header class="mb-8">
        <div class="flex justify-between items-center">
          <h1 class="text-4xl font-bold bg-clip-text text-transparent bg-gradient-to-r from-purple-400 to-pink-600">
            Decor AI Studio
          </h1>
          <button @click="toggleTheme" class="p-2 rounded-full bg-gray-700 hover:bg-gray-600 transition-colors">
            <svg v-if="darkMode" xmlns="http://www.w3.org/2000/svg" class="h-6 w-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 3v1m0 16v1m9-9h-1M4 12H3m15.364 6.364l-.707-.707M6.343 6.343l-.707-.707m12.728 0l-.707.707M6.343 17.657l-.707.707M16 12a4 4 0 11-8 0 4 4 0 018 0z" />
            </svg>
            <svg v-else xmlns="http://www.w3.org/2000/svg" class="h-6 w-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M20.354 15.354A9 9 0 018.646 3.646 9.003 9.003 0 0012 21a9.003 9.003 0 008.354-5.646z" />
            </svg>
          </button>
        </div>
        <p class="text-gray-400 mt-2">
          Create stunning decorative images for social media and client quotes
        </p>
      </header>

      <!-- Main Content -->
      <main class="grid grid-cols-1 lg:grid-cols-2 gap-8">
        <!-- Left Column: Input Controls -->
        <div class="space-y-6">
          <!-- Mode Selector -->
          <div class="bg-gray-800 bg-opacity-50 backdrop-filter backdrop-blur-lg rounded-xl p-6 border border-gray-700 shadow-lg">
            <h2 class="text-xl font-semibold mb-4 text-purple-300">Generation Mode</h2>
            <div class="flex space-x-4">
              <button 
                @click="mode = 'text-to-image'" 
                :class="[mode === 'text-to-image' ? 'bg-purple-600 text-white' : 'bg-gray-700 text-gray-300 hover:bg-gray-600', 'px-4 py-2 rounded-lg transition-colors flex-1']"
              >
                Text to Image
              </button>
              <button 
                @click="mode = 'image-to-image'" 
                :class="[mode === 'image-to-image' ? 'bg-purple-600 text-white' : 'bg-gray-700 text-gray-300 hover:bg-gray-600', 'px-4 py-2 rounded-lg transition-colors flex-1']"
              >
                Image to Image
              </button>
            </div>
          </div>

          <!-- Prompt Input -->
          <PromptInput 
            v-model:prompt="prompt" 
            v-model:negativePrompt="negativePrompt"
            @enhance="enhancePrompt"
            :isEnhancing="isEnhancing"
          />

          <!-- Image Upload (for image-to-image mode) -->
          <div v-if="mode === 'image-to-image'" class="bg-gray-800 bg-opacity-50 backdrop-filter backdrop-blur-lg rounded-xl p-6 border border-gray-700 shadow-lg">
            <h2 class="text-xl font-semibold mb-4 text-purple-300">Upload Image</h2>
            <div 
              class="border-2 border-dashed border-gray-600 rounded-lg p-4 text-center cursor-pointer hover:border-purple-400 transition-colors"
              @click="$refs.fileInput.click()"
              @dragover.prevent="dragover = true"
              @dragleave.prevent="dragover = false"
              @drop.prevent="handleFileDrop"
              :class="{'border-purple-400 bg-purple-900 bg-opacity-20': dragover}"
            >
              <input 
                type="file" 
                ref="fileInput" 
                @change="handleFileChange" 
                accept="image/*" 
                class="hidden"
              >
              <div v-if="!uploadedImage">
                <svg xmlns="http://www.w3.org/2000/svg" class="h-12 w-12 mx-auto text-gray-400" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 16l4.586-4.586a2 2 0 012.828 0L16 16m-2-2l1.586-1.586a2 2 0 012.828 0L20 14m-6-6h.01M6 20h12a2 2 0 002-2V6a2 2 0 00-2-2H6a2 2 0 00-2 2v12a2 2 0 002 2z" />
                </svg>
                <p class="mt-2 text-gray-400">Drag and drop an image here, or click to select</p>
              </div>
              <div v-else class="relative">
                <img :src="uploadedImagePreview" alt="Uploaded image" class="max-h-48 mx-auto rounded">
                <button 
                  @click.stop="removeUploadedImage" 
                  class="absolute top-2 right-2 bg-red-500 rounded-full p-1 hover:bg-red-600 transition-colors"
                >
                  <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12" />
                  </svg>
                </button>
              </div>
            </div>
            <div v-if="mode === 'image-to-image'" class="mt-4">
              <label class="block text-sm font-medium text-gray-400 mb-1">Transformation Strength</label>
              <div class="flex items-center space-x-2">
                <input 
                  type="range" 
                  v-model="strength" 
                  min="0.1" 
                  max="0.9" 
                  step="0.1" 
                  class="w-full h-2 bg-gray-700 rounded-lg appearance-none cursor-pointer"
                >
                <span class="text-gray-300 w-10 text-right">{{ strength }}</span>
              </div>
              <p class="text-xs text-gray-500 mt-1">Higher values = more transformation</p>
            </div>
          </div>

          <!-- Generation Parameters -->
          <div class="bg-gray-800 bg-opacity-50 backdrop-filter backdrop-blur-lg rounded-xl p-6 border border-gray-700 shadow-lg">
            <h2 class="text-xl font-semibold mb-4 text-purple-300">Parameters</h2>
            
            <!-- Output Type -->
            <div class="mb-4">
              <label class="block text-sm font-medium text-gray-400 mb-1">Output Type</label>
              <select 
                v-model="outputType" 
                class="w-full bg-gray-700 border border-gray-600 rounded-lg px-3 py-2 text-white focus:outline-none focus:ring-2 focus:ring-purple-500"
              >
                <option value="instagram_square">Instagram Square (1080×1080)</option>
                <option value="instagram_vertical">Instagram Vertical (1080×1350)</option>
                <option value="pinterest">Pinterest (1000×1500)</option>
                <option value="twitter">Twitter/X (1200×675)</option>
              </select>
            </div>
            
            <!-- Steps -->
            <div class="mb-4">
              <div class="flex justify-between">
                <label class="block text-sm font-medium text-gray-400 mb-1">Steps: {{ steps }}</label>
                <span class="text-xs text-gray-500">20-30 recommended</span>
              </div>
              <input 
                type="range" 
                v-model="steps" 
                min="10" 
                max="50" 
                class="w-full h-2 bg-gray-700 rounded-lg appearance-none cursor-pointer"
              >
            </div>
            
            <!-- Guidance Scale -->
            <div class="mb-4">
              <div class="flex justify-between">
                <label class="block text-sm font-medium text-gray-400 mb-1">Guidance Scale: {{ guidanceScale }}</label>
                <span class="text-xs text-gray-500">7.5-10 recommended</span>
              </div>
              <input 
                type="range" 
                v-model="guidanceScale" 
                min="1" 
                max="20" 
                step="0.5" 
                class="w-full h-2 bg-gray-700 rounded-lg appearance-none cursor-pointer"
              >
            </div>
            
            <!-- Seed -->
            <div class="mb-4">
              <label class="block text-sm font-medium text-gray-400 mb-1">Seed (for reproducibility)</label>
              <div class="flex space-x-2">
                <input 
                  type="number" 
                  v-model="seed" 
                  class="w-full bg-gray-700 border border-gray-600 rounded-lg px-3 py-2 text-white focus:outline-none focus:ring-2 focus:ring-purple-500"
                  min="0"
                  step="1"
                >
                <button 
                  @click="seed = Math.floor(Math.random() * 1000000)" 
                  class="bg-gray-700 hover:bg-gray-600 px-3 py-2 rounded-lg transition-colors"
                  title="Generate random seed"
                >
                  <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 4v5h.582m15.356 2A8.001 8.001 0 004.582 9m0 0H9m11 11v-5h-.581m0 0a8.003 8.003 0 01-15.357-2m15.357 2H15" />
                  </svg>
                </button>
              </div>
            </div>
            
            <!-- Generate Button -->
            <button 
              @click="generateImage" 
              class="w-full bg-gradient-to-r from-purple-600 to-pink-600 hover:from-purple-700 hover:to-pink-700 text-white font-bold py-3 px-4 rounded-lg transition-colors flex items-center justify-center space-x-2 disabled:opacity-50 disabled:cursor-not-allowed"
              :disabled="isGenerating || (mode === 'image-to-image' && !uploadedImage) || !prompt"
            >
              <svg v-if="isGenerating" class="animate-spin -ml-1 mr-2 h-5 w-5 text-white" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
                <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle>
                <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
              </svg>
              <span>{{ isGenerating ? 'Generating...' : 'Generate Image' }}</span>
            </button>
          </div>
        </div>

        <!-- Right Column: Preview -->
        <div>
          <ImagePreview 
            :generatedImage="generatedImage" 
            :isGenerating="isGenerating" 
            :outputType="outputType"
            :prompt="prompt"
            @downloadImage="downloadImage"
            @downloadPdf="downloadPdf"
          />
        </div>
      </main>

      <!-- Footer -->
      <footer class="mt-12 text-center text-gray-500 text-sm">
        <p>Optimized for NVIDIA GeForce RTX 2050 with 4GB VRAM</p>
        <p class="mt-1">© {{ new Date().getFullYear() }} Decor AI Studio</p>
      </footer>
    </div>
  </div>
</template>

<script>
import { ref, computed, onMounted } from 'vue';
import PromptInput from './components/PromptInput.vue';
import ImagePreview from './components/ImagePreview.vue';

export default {
  name: 'App',
  components: {
    PromptInput,
    ImagePreview
  },
  setup() {
    // Theme state
    const darkMode = ref(true);
    const toggleTheme = () => {
      darkMode.value = !darkMode.value;
      // Apply theme changes here if needed
    };

    // Mode state (text-to-image or image-to-image)
    const mode = ref('text-to-image');

    // Prompt state
    const prompt = ref('');
    const negativePrompt = ref('blurry, low quality, distorted');
    const isEnhancing = ref(false);

    // Image upload state (for image-to-image mode)
    const uploadedImage = ref(null);
    const uploadedImagePreview = ref('');
    const dragover = ref(false);
    const strength = ref(0.8);

    // Generation parameters
    const outputType = ref('instagram_square');
    const steps = ref(30);
    const guidanceScale = ref(7.5);
    const seed = ref(42);

    // Generation state
    const isGenerating = ref(false);
    const generatedImage = ref(null);

    // Handle file upload for image-to-image mode
    const handleFileChange = (event) => {
      const file = event.target.files[0];
      if (file && file.type.startsWith('image/')) {
        uploadedImage.value = file;
        const reader = new FileReader();
        reader.onload = (e) => {
          uploadedImagePreview.value = e.target.result;
        };
        reader.readAsDataURL(file);
      }
    };

    const handleFileDrop = (event) => {
      dragover.value = false;
      const file = event.dataTransfer.files[0];
      if (file && file.type.startsWith('image/')) {
        uploadedImage.value = file;
        const reader = new FileReader();
        reader.onload = (e) => {
          uploadedImagePreview.value = e.target.result;
        };
        reader.readAsDataURL(file);
      }
    };

    const removeUploadedImage = () => {
      uploadedImage.value = null;
      uploadedImagePreview.value = '';
    };

    // Enhance prompt using Groq API
    const enhancePrompt = async () => {
      if (!prompt.value) return;
      
      isEnhancing.value = true;
      try {
        const response = await fetch('/api/enhance-prompt', {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
          },
          body: JSON.stringify({ prompt: prompt.value }),
        });
        
        if (!response.ok) {
          throw new Error('Failed to enhance prompt');
        }
        
        const data = await response.json();
        prompt.value = data.enhanced_prompt;
        negativePrompt.value = data.negative_prompt;
      } catch (error) {
        console.error('Error enhancing prompt:', error);
        // Show error notification
      } finally {
        isEnhancing.value = false;
      }
    };

    // Generate image
    const generateImage = async () => {
      if (!prompt.value) return;
      
      isGenerating.value = true;
      generatedImage.value = null;
      
      try {
        let endpoint, formData;
        
        if (mode.value === 'text-to-image') {
          endpoint = '/api/generate';
          formData = new FormData();
          formData.append('prompt', prompt.value);
          formData.append('negative_prompt', negativePrompt.value);
          formData.append('steps', steps.value);
          formData.append('guidance_scale', guidanceScale.value);
          formData.append('seed', seed.value);
          formData.append('output_type', outputType.value);
        } else {
          endpoint = '/api/image-to-image';
          formData = new FormData();
          formData.append('file', uploadedImage.value);
          formData.append('prompt', prompt.value);
          formData.append('negative_prompt', negativePrompt.value);
          formData.append('strength', strength.value);
          formData.append('steps', steps.value);
          formData.append('guidance_scale', guidanceScale.value);
          formData.append('seed', seed.value);
          formData.append('output_type', outputType.value);
        }
        
        const response = await fetch(endpoint, {
          method: 'POST',
          body: formData,
        });
        
        if (!response.ok) {
          throw new Error('Failed to generate image');
        }
        
        const blob = await response.blob();
        generatedImage.value = URL.createObjectURL(blob);
      } catch (error) {
        console.error('Error generating image:', error);
        // Show error notification
      } finally {
        isGenerating.value = false;
      }
    };

    // Download generated image
    const downloadImage = () => {
      if (!generatedImage.value) return;
      
      const a = document.createElement('a');
      a.href = generatedImage.value;
      a.download = `decor-ai-${new Date().getTime()}.png`;
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
    };

    // Download PDF quote
    const downloadPdf = async () => {
      if (!generatedImage.value || !prompt.value) return;
      
      try {
        // Convert blob URL to blob
        const response = await fetch(generatedImage.value);
        const blob = await response.blob();
        
        // Create form data
        const formData = new FormData();
        formData.append('image', blob, 'image.png');
        formData.append('prompt', prompt.value);
        
        // Request PDF generation
        const pdfResponse = await fetch('/api/generate-quote', {
          method: 'POST',
          body: formData,
        });
        
        if (!pdfResponse.ok) {
          throw new Error('Failed to generate PDF');
        }
        
        // Download the PDF
        const pdfBlob = await pdfResponse.blob();
        const pdfUrl = URL.createObjectURL(pdfBlob);
        const a = document.createElement('a');
        a.href = pdfUrl;
        a.download = `decor-quote-${new Date().getTime()}.pdf`;
        document.body.appendChild(a);
        a.click();
        document.body.removeChild(a);
        URL.revokeObjectURL(pdfUrl);
      } catch (error) {
        console.error('Error generating PDF:', error);
        // Show error notification
      }
    };

    // Initialize with random seed
    onMounted(() => {
      seed.value = Math.floor(Math.random() * 1000000);
    });

    return {
      // Theme
      darkMode,
      toggleTheme,
      
      // Mode
      mode,
      
      // Prompt
      prompt,
      negativePrompt,
      isEnhancing,
      enhancePrompt,
      
      // Image upload
      uploadedImage,
      uploadedImagePreview,
      dragover,
      handleFileChange,
      handleFileDrop,
      removeUploadedImage,
      strength,
      
      // Generation parameters
      outputType,
      steps,
      guidanceScale,
      seed,
      
      // Generation
      isGenerating,
      generatedImage,
      generateImage,
      
      // Download
      downloadImage,
      downloadPdf
    };
  }
};
</script>

<style>
/* Global styles */
@import 'tailwindcss/base';
@import 'tailwindcss/components';
@import 'tailwindcss/utilities';

/* Custom styles */
input[type="range"] {
  -webkit-appearance: none;
  height: 8px;
  border-radius: 4px;
  background: #4B5563;
  outline: none;
}

input[type="range"]::-webkit-slider-thumb {
  -webkit-appearance: none;
  appearance: none;
  width: 18px;
  height: 18px;
  border-radius: 50%;
  background: #A855F7;
  cursor: pointer;
  transition: background 0.2s;
}

input[type="range"]::-webkit-slider-thumb:hover {
  background: #9333EA;
}

input[type="range"]::-moz-range-thumb {
  width: 18px;
  height: 18px;
  border: none;
  border-radius: 50%;
  background: #A855F7;
  cursor: pointer;
  transition: background 0.2s;
}

input[type="range"]::-moz-range-thumb:hover {
  background: #9333EA;
}

/* Glassmorphism effect */
.backdrop-filter {
  backdrop-filter: blur(12px);
  -webkit-backdrop-filter: blur(12px);
}
</style>