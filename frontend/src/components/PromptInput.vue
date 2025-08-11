<template>
  <div class="bg-gray-800 bg-opacity-50 backdrop-filter backdrop-blur-lg rounded-xl p-6 border border-gray-700 shadow-lg">
    <div class="flex justify-between items-center mb-4">
      <h2 class="text-xl font-semibold text-purple-300">Prompt</h2>
      <button 
        @click="$emit('enhance')" 
        class="px-3 py-1 bg-purple-600 hover:bg-purple-700 rounded-lg text-sm flex items-center space-x-1 transition-colors disabled:opacity-50 disabled:cursor-not-allowed"
        :disabled="isEnhancing || !prompt"
      >
        <svg v-if="isEnhancing" class="animate-spin h-4 w-4 text-white" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
          <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle>
          <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
        </svg>
        <svg v-else xmlns="http://www.w3.org/2000/svg" class="h-4 w-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 10V3L4 14h7v7l9-11h-7z" />
        </svg>
        <span>{{ isEnhancing ? 'Enhancing...' : 'Enhance with AI' }}</span>
      </button>
    </div>
    
    <!-- Positive Prompt -->
    <div class="mb-4">
      <label class="block text-sm font-medium text-gray-400 mb-1">Positive Prompt</label>
      <textarea 
        v-model="localPrompt" 
        @input="updatePrompt"
        placeholder="Describe the decoration image you want to generate (e.g., 'bohemian baby shower, golden accents')"
        class="w-full h-24 bg-gray-700 border border-gray-600 rounded-lg px-3 py-2 text-white focus:outline-none focus:ring-2 focus:ring-purple-500 placeholder-gray-500"
      ></textarea>
      <div class="flex justify-between mt-1">
        <p class="text-xs text-gray-500">Be specific about style, colors, lighting, and quality</p>
        <p class="text-xs text-gray-500">{{ localPrompt.length }} chars</p>
      </div>
    </div>
    
    <!-- Negative Prompt -->
    <div>
      <div class="flex justify-between items-center mb-1">
        <label class="block text-sm font-medium text-gray-400">Negative Prompt</label>
        <button 
          @click="resetNegativePrompt" 
          class="text-xs text-gray-500 hover:text-gray-300 transition-colors"
        >
          Reset to default
        </button>
      </div>
      <textarea 
        v-model="localNegativePrompt" 
        @input="updateNegativePrompt"
        placeholder="Elements to avoid in the image (e.g., 'blurry, low quality, distorted')"
        class="w-full h-16 bg-gray-700 border border-gray-600 rounded-lg px-3 py-2 text-white focus:outline-none focus:ring-2 focus:ring-purple-500 placeholder-gray-500"
      ></textarea>
      <p class="text-xs text-gray-500 mt-1">Specify what you don't want in the image</p>
    </div>
    
    <!-- Sample Prompts -->
    <div class="mt-4">
      <div class="flex justify-between items-center mb-2">
        <label class="block text-sm font-medium text-gray-400">Sample Prompts</label>
        <button 
          @click="showSamples = !showSamples" 
          class="text-xs text-purple-400 hover:text-purple-300 transition-colors flex items-center"
        >
          {{ showSamples ? 'Hide' : 'Show' }} samples
          <svg xmlns="http://www.w3.org/2000/svg" class="h-3 w-3 ml-1" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7" />
          </svg>
        </button>
      </div>
      <div v-if="showSamples" class="grid grid-cols-1 gap-2 mt-2">
        <button 
          v-for="(sample, index) in samplePrompts" 
          :key="index"
          @click="applySamplePrompt(sample)"
          class="text-left text-sm bg-gray-700 hover:bg-gray-600 rounded-lg px-3 py-2 text-gray-300 transition-colors truncate"
        >
          {{ sample }}
        </button>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, watch } from 'vue';

export default {
  name: 'PromptInput',
  props: {
    prompt: {
      type: String,
      required: true
    },
    negativePrompt: {
      type: String,
      required: true
    },
    isEnhancing: {
      type: Boolean,
      default: false
    }
  },
  emits: ['update:prompt', 'update:negativePrompt', 'enhance'],
  setup(props, { emit }) {
    const localPrompt = ref(props.prompt);
    const localNegativePrompt = ref(props.negativePrompt);
    const showSamples = ref(false);
    
    // Sample prompts
    const samplePrompts = [
      "bohemian baby shower, golden accents, soft pastel colors, lush greenery, aesthetic decor, high detail, warm lighting",
      "modern minimalist living room, neutral tones, wooden furniture, bright lighting",
      "cozy Scandinavian bedroom, pastel linens, soft lighting, wooden accents",
      "luxury dining room, marble table, golden accents, elegant decor, warm lighting",
      "trendy home office, minimalist desk, pastel colors, bright and clean"
    ];
    
    // Watch for prop changes
    watch(() => props.prompt, (newValue) => {
      localPrompt.value = newValue;
    });
    
    watch(() => props.negativePrompt, (newValue) => {
      localNegativePrompt.value = newValue;
    });
    
    // Update methods
    const updatePrompt = () => {
      emit('update:prompt', localPrompt.value);
    };
    
    const updateNegativePrompt = () => {
      emit('update:negativePrompt', localNegativePrompt.value);
    };
    
    // Reset negative prompt to default
    const resetNegativePrompt = () => {
      localNegativePrompt.value = "blurry, low quality, distorted";
      emit('update:negativePrompt', localNegativePrompt.value);
    };
    
    // Apply sample prompt
    const applySamplePrompt = (sample) => {
      localPrompt.value = sample;
      emit('update:prompt', sample);
    };
    
    return {
      localPrompt,
      localNegativePrompt,
      showSamples,
      samplePrompts,
      updatePrompt,
      updateNegativePrompt,
      resetNegativePrompt,
      applySamplePrompt
    };
  }
};
</script>