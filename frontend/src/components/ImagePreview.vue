<template>
  <div class="bg-gray-800 bg-opacity-50 backdrop-filter backdrop-blur-lg rounded-xl p-6 border border-gray-700 shadow-lg h-full flex flex-col">
    <h2 class="text-xl font-semibold mb-4 text-purple-300">Preview</h2>
    
    <!-- Image Preview Area -->
    <div class="flex-grow flex flex-col items-center justify-center">
      <!-- Loading State -->
      <div v-if="isGenerating" class="text-center">
        <div class="w-32 h-32 mx-auto mb-4 relative">
          <svg class="animate-spin w-full h-full text-purple-500" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
            <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle>
            <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
          </svg>
          <div class="absolute inset-0 flex items-center justify-center">
            <div class="text-white text-sm font-medium">{{ generationProgress }}%</div>
          </div>
        </div>
        <p class="text-gray-300 text-lg font-medium">Generating Image</p>
        <p class="text-gray-500 text-sm mt-2">This may take 15-30 seconds on RTX 2050</p>
      </div>
      
      <!-- Empty State -->
      <div v-else-if="!generatedImage" class="text-center">
        <div class="w-32 h-32 mx-auto mb-4 rounded-lg border-2 border-dashed border-gray-600 flex items-center justify-center">
          <svg xmlns="http://www.w3.org/2000/svg" class="h-12 w-12 text-gray-500" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 16l4.586-4.586a2 2 0 012.828 0L16 16m-2-2l1.586-1.586a2 2 0 012.828 0L20 14m-6-6h.01M6 20h12a2 2 0 002-2V6a2 2 0 00-2-2H6a2 2 0 00-2 2v12a2 2 0 002 2z" />
          </svg>
        </div>
        <p class="text-gray-400">Enter a prompt and click Generate</p>
      </div>
      
      <!-- Generated Image -->
      <div v-else class="w-full">
        <!-- Social Media Preview Frame -->
        <div class="relative max-w-md mx-auto">
          <!-- Instagram Frame (Square) -->
          <div v-if="outputType === 'instagram_square'" class="instagram-frame">
            <div class="bg-gradient-to-tr from-purple-600 via-pink-500 to-orange-400 p-1 rounded-xl">
              <div class="bg-white dark:bg-gray-900 p-1 rounded-lg">
                <div class="flex items-center p-2">
                  <div class="w-8 h-8 rounded-full bg-gradient-to-tr from-yellow-400 to-purple-600"></div>
                  <div class="ml-2">
                    <div class="text-sm font-semibold text-gray-900 dark:text-white">decor_ai_studio</div>
                  </div>
                </div>
                <img :src="generatedImage" alt="Generated image" class="w-full aspect-square object-cover" />
                <div class="p-2">
                  <div class="flex space-x-4">
                    <svg xmlns="http://www.w3.org/2000/svg" class="h-6 w-6 text-gray-900 dark:text-white" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4.318 6.318a4.5 4.5 0 000 6.364L12 20.364l7.682-7.682a4.5 4.5 0 00-6.364-6.364L12 7.636l-1.318-1.318a4.5 4.5 0 00-6.364 0z" />
                    </svg>
                    <svg xmlns="http://www.w3.org/2000/svg" class="h-6 w-6 text-gray-900 dark:text-white" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 12h.01M12 12h.01M16 12h.01M21 12c0 4.418-4.03 8-9 8a9.863 9.863 0 01-4.255-.949L3 20l1.395-3.72C3.512 15.042 3 13.574 3 12c0-4.418 4.03-8 9-8s9 3.582 9 8z" />
                    </svg>
                    <svg xmlns="http://www.w3.org/2000/svg" class="h-6 w-6 text-gray-900 dark:text-white" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8.684 13.342C8.886 12.938 9 12.482 9 12c0-.482-.114-.938-.316-1.342m0 2.684a3 3 0 110-2.684m0 2.684l6.632 3.316m-6.632-6l6.632-3.316m0 0a3 3 0 105.367-2.684 3 3 0 00-5.367 2.684zm0 9.316a3 3 0 105.368 2.684 3 3 0 00-5.368-2.684z" />
                    </svg>
                  </div>
                  <div class="mt-2 text-sm text-gray-900 dark:text-white truncate">
                    <span class="font-semibold">decor_ai_studio</span> {{ truncatedPrompt }}
                  </div>
                </div>
              </div>
            </div>
          </div>
          
          <!-- Instagram Vertical -->
          <div v-else-if="outputType === 'instagram_vertical'" class="instagram-frame">
            <div class="bg-gradient-to-tr from-purple-600 via-pink-500 to-orange-400 p-1 rounded-xl">
              <div class="bg-white dark:bg-gray-900 p-1 rounded-lg">
                <div class="flex items-center p-2">
                  <div class="w-8 h-8 rounded-full bg-gradient-to-tr from-yellow-400 to-purple-600"></div>
                  <div class="ml-2">
                    <div class="text-sm font-semibold text-gray-900 dark:text-white">decor_ai_studio</div>
                  </div>
                </div>
                <img :src="generatedImage" alt="Generated image" class="w-full aspect-[4/5] object-cover" />
                <div class="p-2">
                  <div class="flex space-x-4">
                    <svg xmlns="http://www.w3.org/2000/svg" class="h-6 w-6 text-gray-900 dark:text-white" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4.318 6.318a4.5 4.5 0 000 6.364L12 20.364l7.682-7.682a4.5 4.5 0 00-6.364-6.364L12 7.636l-1.318-1.318a4.5 4.5 0 00-6.364 0z" />
                    </svg>
                    <svg xmlns="http://www.w3.org/2000/svg" class="h-6 w-6 text-gray-900 dark:text-white" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 12h.01M12 12h.01M16 12h.01M21 12c0 4.418-4.03 8-9 8a9.863 9.863 0 01-4.255-.949L3 20l1.395-3.72C3.512 15.042 3 13.574 3 12c0-4.418 4.03-8 9-8s9 3.582 9 8z" />
                    </svg>
                    <svg xmlns="http://www.w3.org/2000/svg" class="h-6 w-6 text-gray-900 dark:text-white" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8.684 13.342C8.886 12.938 9 12.482 9 12c0-.482-.114-.938-.316-1.342m0 2.684a3 3 0 110-2.684m0 2.684l6.632 3.316m-6.632-6l6.632-3.316m0 0a3 3 0 105.367-2.684 3 3 0 00-5.367 2.684zm0 9.316a3 3 0 105.368 2.684 3 3 0 00-5.368-2.684z" />
                    </svg>
                  </div>
                  <div class="mt-2 text-sm text-gray-900 dark:text-white truncate">
                    <span class="font-semibold">decor_ai_studio</span> {{ truncatedPrompt }}
                  </div>
                </div>
              </div>
            </div>
          </div>
          
          <!-- Pinterest Frame -->
          <div v-else-if="outputType === 'pinterest'" class="pinterest-frame">
            <div class="bg-white dark:bg-gray-900 rounded-2xl overflow-hidden shadow-xl">
              <img :src="generatedImage" alt="Generated image" class="w-full aspect-[2/3] object-cover" />
              <div class="p-4">
                <div class="text-sm font-semibold text-gray-900 dark:text-white truncate">{{ truncatedPrompt }}</div>
                <div class="mt-2 flex items-center">
                  <div class="w-8 h-8 rounded-full bg-red-600 flex items-center justify-center text-white font-bold">D</div>
                  <div class="ml-2 text-xs text-gray-700 dark:text-gray-300">Decor AI Studio</div>
                </div>
              </div>
            </div>
          </div>
          
          <!-- Twitter/X Frame -->
          <div v-else-if="outputType === 'twitter'" class="twitter-frame">
            <div class="bg-white dark:bg-gray-900 rounded-xl overflow-hidden border border-gray-200 dark:border-gray-700">
              <div class="p-4">
                <div class="flex items-center">
                  <div class="w-10 h-10 rounded-full bg-blue-400 flex items-center justify-center text-white font-bold">D</div>
                  <div class="ml-3">
                    <div class="text-gray-900 dark:text-white font-semibold">Decor AI Studio</div>
                    <div class="text-gray-500 text-sm">@decor_ai_studio</div>
                  </div>
                </div>
                <div class="mt-3 text-gray-900 dark:text-white">
                  {{ truncatedPrompt }}
                </div>
                <div class="mt-3">
                  <img :src="generatedImage" alt="Generated image" class="w-full rounded-xl aspect-[16/9] object-cover" />
                </div>
                <div class="mt-3 flex justify-between text-gray-500">
                  <div class="flex items-center space-x-1">
                    <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 12h.01M12 12h.01M16 12h.01M21 12c0 4.418-4.03 8-9 8a9.863 9.863 0 01-4.255-.949L3 20l1.395-3.72C3.512 15.042 3 13.574 3 12c0-4.418 4.03-8 9-8s9 3.582 9 8z" />
                    </svg>
                    <span>42</span>
                  </div>
                  <div class="flex items-center space-x-1">
                    <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8.684 13.342C8.886 12.938 9 12.482 9 12c0-.482-.114-.938-.316-1.342m0 2.684a3 3 0 110-2.684m0 2.684l6.632 3.316m-6.632-6l6.632-3.316m0 0a3 3 0 105.367-2.684 3 3 0 00-5.367 2.684zm0 9.316a3 3 0 105.368 2.684 3 3 0 00-5.368-2.684z" />
                    </svg>
                    <span>128</span>
                  </div>
                  <div class="flex items-center space-x-1">
                    <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4.318 6.318a4.5 4.5 0 000 6.364L12 20.364l7.682-7.682a4.5 4.5 0 00-6.364-6.364L12 7.636l-1.318-1.318a4.5 4.5 0 00-6.364 0z" />
                    </svg>
                    <span>512</span>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
        
        <!-- Image Info -->
        <div class="mt-4 text-center">
          <p class="text-gray-400 text-sm">
            {{ getOutputDimensions() }} • Generated with Stable Diffusion v1.5
          </p>
        </div>
        
        <!-- Download Buttons -->
        <div class="mt-4 flex space-x-4 justify-center">
          <button 
            @click="$emit('downloadImage')" 
            class="flex items-center space-x-2 bg-purple-600 hover:bg-purple-700 text-white px-4 py-2 rounded-lg transition-colors"
          >
            <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 16v1a3 3 0 003 3h10a3 3 0 003-3v-1m-4-4l-4 4m0 0l-4-4m4 4V4" />
            </svg>
            <span>Download PNG</span>
          </button>
          <button 
            @click="$emit('downloadPdf')" 
            class="flex items-center space-x-2 bg-gray-700 hover:bg-gray-600 text-white px-4 py-2 rounded-lg transition-colors"
          >
            <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
            </svg>
            <span>Download PDF</span>
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, computed, onMounted, watch as vueWatch } from 'vue';

export default {
  name: 'ImagePreview',
  props: {
    generatedImage: {
      type: String,
      default: null
    },
    isGenerating: {
      type: Boolean,
      default: false
    },
    outputType: {
      type: String,
      default: 'instagram_square'
    },
    prompt: {
      type: String,
      default: ''
    }
  },
  emits: ['downloadImage', 'downloadPdf'],
  setup(props) {
    // Simulated generation progress
    const generationProgress = ref(0);
    const progressInterval = ref(null);
    
    // Truncate prompt for display
    const truncatedPrompt = computed(() => {
      return props.prompt.length > 60 ? props.prompt.substring(0, 60) + '...' : props.prompt;
    });
    
    // Get dimensions based on output type
    const getOutputDimensions = () => {
      switch (props.outputType) {
        case 'instagram_square':
          return '1080×1080 px';
        case 'instagram_vertical':
          return '1080×1350 px';
        case 'pinterest':
          return '1000×1500 px';
        case 'twitter':
          return '1200×675 px';
        default:
          return '512×512 px';
      }
    };
    
    // Function to handle generation progress
    const handleGenerationProgress = () => {
      // Watch for generation state changes
      if (props.isGenerating) {
        // Reset progress
        generationProgress.value = 0;
        
        // Start progress simulation
        progressInterval.value = setInterval(() => {
          if (generationProgress.value < 95) {
            // Simulate non-linear progress (faster at start, slower near end)
            const increment = Math.max(1, 10 - Math.floor(generationProgress.value / 10));
            generationProgress.value = Math.min(95, generationProgress.value + increment);
          }
        }, 500);
      } else {
        // Clear interval and set to 100% if done
        if (progressInterval.value) {
          clearInterval(progressInterval.value);
          progressInterval.value = null;
        }
        
        if (props.generatedImage) {
          generationProgress.value = 100;
        }
      }
    };
    
    // Watch for prop changes
    vueWatch(() => props.isGenerating, () => {
      handleGenerationProgress();
    });
    
    // Initialize on mount
    onMounted(() => {
      handleGenerationProgress();
    });
    
    return {
      generationProgress,
      truncatedPrompt,
      getOutputDimensions
    };
  }
};
</script>

<style scoped>
.instagram-frame, .pinterest-frame, .twitter-frame {
  filter: drop-shadow(0 10px 8px rgb(0 0 0 / 0.04)) drop-shadow(0 4px 3px rgb(0 0 0 / 0.1));
  transition: transform 0.2s;
}

.instagram-frame:hover, .pinterest-frame:hover, .twitter-frame:hover {
  transform: scale(1.02);
}
</style>