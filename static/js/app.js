// Decor AI Studio - Main JavaScript

// DOM Elements
const elements = {
    // Theme toggle
    themeToggle: document.getElementById('theme-toggle'),
    lightIcon: document.getElementById('light-icon'),
    darkIcon: document.getElementById('dark-icon'),
    
    // Mode selection
    textToImageBtn: document.getElementById('text-to-image-btn'),
    imageToImageBtn: document.getElementById('image-to-image-btn'),
    imageUploadContainer: document.getElementById('image-upload-container'),
    
    // Prompt inputs
    promptInput: document.getElementById('prompt-input'),
    negativePromptInput: document.getElementById('negative-prompt-input'),
    promptChars: document.getElementById('prompt-chars'),
    enhancePromptBtn: document.getElementById('enhance-prompt-btn'),
    enhanceLoading: document.getElementById('enhance-loading'),
    enhanceIcon: document.getElementById('enhance-icon'),
    enhanceText: document.getElementById('enhance-text'),
    resetNegativeBtn: document.getElementById('reset-negative-btn'),
    
    // Sample prompts
    toggleSamplesBtn: document.getElementById('toggle-samples-btn'),
    samplePrompts: document.getElementById('sample-prompts'),
    
    // Image upload
    dropArea: document.getElementById('drop-area'),
    fileInput: document.getElementById('file-input'),
    uploadPlaceholder: document.getElementById('upload-placeholder'),
    imagePreviewContainer: document.getElementById('image-preview-container'),
    uploadedImagePreview: document.getElementById('uploaded-image-preview'),
    removeImageBtn: document.getElementById('remove-image-btn'),
    strengthSlider: document.getElementById('strength-slider'),
    strengthValue: document.getElementById('strength-value'),
    
    // Generation parameters
    outputType: document.getElementById('output-type'),
    stepsSlider: document.getElementById('steps-slider'),
    stepsLabel: document.getElementById('steps-label'),
    guidanceScaleSlider: document.getElementById('guidance-scale-slider'),
    guidanceScaleLabel: document.getElementById('guidance-scale-label'),
    seedInput: document.getElementById('seed-input'),
    randomSeedBtn: document.getElementById('random-seed-btn'),
    
    // Generate button
    generateBtn: document.getElementById('generate-btn'),
    generateLoading: document.getElementById('generate-loading'),
    generateText: document.getElementById('generate-text'),
    
    // Preview
    previewContainer: document.getElementById('preview-container'),
    loadingState: document.getElementById('loading-state'),
    emptyState: document.getElementById('empty-state'),
    imagePreview: document.getElementById('image-preview'),
    generationProgress: document.getElementById('generation-progress'),
    generatedImage: document.getElementById('generated-image'),
    truncatedPrompt: document.getElementById('truncated-prompt'),
    generationTime: document.getElementById('generation-time'),
    
    // Preview frames
    previewFrames: document.getElementById('preview-frames'),
    instagramSquareFrame: document.getElementById('instagram-square-frame'),
    instagramVerticalFrame: document.getElementById('instagram-vertical-frame'),
    pinterestFrame: document.getElementById('pinterest-frame'),
    twitterFrame: document.getElementById('twitter-frame'),
    
    // Action buttons
    downloadBtn: document.getElementById('download-btn'),
    quoteBtn: document.getElementById('quote-btn')
};

// State
const state = {
    mode: 'text-to-image',
    darkMode: true,
    showSamples: false,
    isEnhancing: false,
    isGenerating: false,
    uploadedImage: null,
    generatedImagePath: null,
    samplePromptsList: [
        "Bohemian baby shower decoration with golden accents and eucalyptus",
        "Minimalist Scandinavian living room with natural light",
        "Rustic farmhouse kitchen with vintage elements",
        "Modern industrial office space with plants",
        "Coastal bedroom with blue and white color scheme",
        "Art deco inspired dining room with geometric patterns",
        "Japanese zen garden with stone elements",
        "Moroccan inspired patio with colorful textiles"
    ]
};

// Initialize the application
function init() {
    // Load sample prompts
    loadSamplePrompts();
    
    // Set up event listeners
    setupEventListeners();
    
    // Update UI based on initial state
    updateUI();
}

// Load sample prompts into the UI
function loadSamplePrompts() {
    elements.samplePrompts.innerHTML = '';
    
    state.samplePromptsList.forEach(prompt => {
        const button = document.createElement('button');
        button.className = 'text-left text-sm bg-gray-700 hover:bg-gray-600 rounded-lg px-3 py-2 text-gray-300 transition-colors truncate';
        button.textContent = prompt;
        button.addEventListener('click', () => applySamplePrompt(prompt));
        
        elements.samplePrompts.appendChild(button);
    });
}

// Apply a sample prompt
function applySamplePrompt(prompt) {
    elements.promptInput.value = prompt;
    updatePromptCharCount();
    validateForm();
}

// Set up all event listeners
function setupEventListeners() {
    // Theme toggle
    elements.themeToggle.addEventListener('click', toggleTheme);
    
    // Mode selection
    elements.textToImageBtn.addEventListener('click', () => setMode('text-to-image'));
    elements.imageToImageBtn.addEventListener('click', () => setMode('image-to-image'));
    
    // Prompt inputs
    elements.promptInput.addEventListener('input', () => {
        updatePromptCharCount();
        validateForm();
    });
    elements.negativePromptInput.addEventListener('input', validateForm);
    elements.enhancePromptBtn.addEventListener('click', enhancePrompt);
    elements.resetNegativeBtn.addEventListener('click', resetNegativePrompt);
    
    // Sample prompts
    elements.toggleSamplesBtn.addEventListener('click', toggleSamplePrompts);
    
    // Image upload
    elements.dropArea.addEventListener('click', () => elements.fileInput.click());
    elements.fileInput.addEventListener('change', handleFileChange);
    elements.dropArea.addEventListener('dragover', (e) => {
        e.preventDefault();
        elements.dropArea.classList.add('border-purple-400', 'bg-purple-900', 'bg-opacity-20');
    });
    elements.dropArea.addEventListener('dragleave', (e) => {
        e.preventDefault();
        elements.dropArea.classList.remove('border-purple-400', 'bg-purple-900', 'bg-opacity-20');
    });
    elements.dropArea.addEventListener('drop', handleFileDrop);
    elements.removeImageBtn.addEventListener('click', removeUploadedImage);
    elements.strengthSlider.addEventListener('input', updateStrengthValue);
    
    // Generation parameters
    elements.stepsSlider.addEventListener('input', updateStepsLabel);
    elements.guidanceScaleSlider.addEventListener('input', updateGuidanceScaleLabel);
    elements.randomSeedBtn.addEventListener('click', generateRandomSeed);
    elements.outputType.addEventListener('change', updatePreviewFrame);
    
    // Generate button
    elements.generateBtn.addEventListener('click', generateImage);
    
    // Action buttons
    elements.downloadBtn.addEventListener('click', downloadImage);
    elements.quoteBtn.addEventListener('click', generateQuote);
}

// Toggle dark/light theme
function toggleTheme() {
    state.darkMode = !state.darkMode;
    document.documentElement.classList.toggle('dark', state.darkMode);
    elements.lightIcon.classList.toggle('hidden', state.darkMode);
    elements.darkIcon.classList.toggle('hidden', !state.darkMode);
}

// Set the generation mode
function setMode(mode) {
    state.mode = mode;
    
    // Update UI
    if (mode === 'text-to-image') {
        elements.textToImageBtn.classList.add('bg-purple-600', 'text-white');
        elements.textToImageBtn.classList.remove('bg-gray-700', 'text-gray-300', 'hover:bg-gray-600');
        
        elements.imageToImageBtn.classList.remove('bg-purple-600', 'text-white');
        elements.imageToImageBtn.classList.add('bg-gray-700', 'text-gray-300', 'hover:bg-gray-600');
        
        elements.imageUploadContainer.classList.add('hidden');
    } else {
        elements.imageToImageBtn.classList.add('bg-purple-600', 'text-white');
        elements.imageToImageBtn.classList.remove('bg-gray-700', 'text-gray-300', 'hover:bg-gray-600');
        
        elements.textToImageBtn.classList.remove('bg-purple-600', 'text-white');
        elements.textToImageBtn.classList.add('bg-gray-700', 'text-gray-300', 'hover:bg-gray-600');
        
        elements.imageUploadContainer.classList.remove('hidden');
    }
    
    validateForm();
}

// Update prompt character count
function updatePromptCharCount() {
    const count = elements.promptInput.value.length;
    elements.promptChars.textContent = `${count} chars`;
}

// Validate form inputs and update button states
function validateForm() {
    const prompt = elements.promptInput.value.trim();
    const isValid = prompt.length > 0 && 
                   (state.mode === 'text-to-image' || state.uploadedImage !== null);
    
    // Enable/disable buttons
    elements.enhancePromptBtn.disabled = !prompt || state.isEnhancing;
    elements.generateBtn.disabled = !isValid || state.isGenerating;

    return isValid;
}

// Enhance prompt with AI
async function enhancePrompt() {
    const prompt = elements.promptInput.value.trim();
    if (!prompt) return;
    
    // Update UI to show loading state
    state.isEnhancing = true;
    elements.enhancePromptBtn.disabled = true;
    elements.enhanceLoading.classList.remove('hidden');
    elements.enhanceIcon.classList.add('hidden');
    elements.enhanceText.textContent = 'Enhancing...';
    
    try {
        // Call the API to enhance the prompt
        const response = await fetch('/api/enhance-prompt', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ prompt })
        });
        
        if (!response.ok) {
            throw new Error('Failed to enhance prompt');
        }
        
        const data = await response.json();
        
        // Update the prompt inputs with the enhanced prompts
        elements.promptInput.value = data.enhanced_prompt;
        elements.negativePromptInput.value = data.negative_prompt;
        
        // Update character count
        updatePromptCharCount();
    } catch (error) {
        console.error('Error enhancing prompt:', error);
        alert('Failed to enhance prompt. Please try again.');
    } finally {
        // Reset UI
        state.isEnhancing = false;
        elements.enhancePromptBtn.disabled = false;
        elements.enhanceLoading.classList.add('hidden');
        elements.enhanceIcon.classList.remove('hidden');
        elements.enhanceText.textContent = 'Enhance with AI';
        
        validateForm();
    }
}

// Reset negative prompt to default
function resetNegativePrompt() {
    elements.negativePromptInput.value = 'blurry, low quality, distorted';
}

// Toggle sample prompts visibility
function toggleSamplePrompts() {
    state.showSamples = !state.showSamples;
    elements.samplePrompts.classList.toggle('hidden', !state.showSamples);
    
    const toggleText = elements.toggleSamplesBtn.childNodes[0];
    toggleText.textContent = state.showSamples ? 'Hide samples' : 'Show samples';
}

// Handle file input change
function handleFileChange(event) {
    const file = event.target.files[0];
    if (file) {
        processUploadedFile(file);
    }
}

// Handle file drop
function handleFileDrop(event) {
    event.preventDefault();
    elements.dropArea.classList.remove('border-purple-400', 'bg-purple-900', 'bg-opacity-20');
    
    const file = event.dataTransfer.files[0];
    if (file) {
        processUploadedFile(file);
    }
}

// Process the uploaded file
function processUploadedFile(file) {
    // Check if file is an image
    if (!file.type.startsWith('image/')) {
        alert('Please upload an image file');
        return;
    }
    
    // Create a URL for the file
    state.uploadedImage = file;
    const imageUrl = URL.createObjectURL(file);
    
    // Update UI
    elements.uploadedImagePreview.src = imageUrl;
    elements.uploadPlaceholder.classList.add('hidden');
    elements.imagePreviewContainer.classList.remove('hidden');
    
    validateForm();
}

function removeUploadedImage(event) {
    event.stopPropagation();
    
    // Reset state
    state.uploadedImage = null;
    elements.fileInput.value = '';
    
    // Update UI
    elements.uploadPlaceholder.classList.remove('hidden');
    elements.imagePreviewContainer.classList.add('hidden');
    
    validateForm();
}

// Update strength value display
function updateStrengthValue() {
    elements.strengthValue.textContent = elements.strengthSlider.value;
}

// Initialize WebSocket connection
function initWebSocket() {
    // Generate a unique client ID if not already set
    if (!clientId) {
        clientId = 'client-' + Math.random().toString(36).substr(2, 9);
    }
    
    // Close existing connection if any
    if (ws) {
        ws.close();
    }
    
    // Create new WebSocket connection
    const protocol = window.location.protocol === 'https:' ? 'wss://' : 'ws://';
    const wsUrl = protocol + window.location.host + '/ws/' + clientId;
    ws = new WebSocket(wsUrl);
    
    // Handle WebSocket connection opened
    ws.onopen = function() {
        console.log('WebSocket connection established');
    };
    
    // Handle WebSocket messages
    ws.onmessage = function(event) {
        try {
            const data = JSON.parse(event.data);
            if (data.type === 'progress') {
                updateProgressBar(data.progress);
            }
        } catch (e) {
            console.error('Error parsing WebSocket message:', e);
        }
    };
    
    // Handle WebSocket errors
    ws.onerror = function(error) {
        console.error('WebSocket error:', error);
    };
    
    // Handle WebSocket connection closed
    ws.onclose = function() {
        console.log('WebSocket connection closed');
    };
}

// Update progress bar
function updateProgressBar(progress) {
    const progressBar = document.getElementById('generation-progress');
    const progressText = document.getElementById('generation-progress-text');
    
    // Update progress bar
    progressBar.style.width = progress + '%';
    progressBar.setAttribute('aria-valuenow', progress);
    progressText.textContent = progress + '%';
    
    // If generation is complete, update the UI
    if (progress >= 100) {
        const generationTime = ((Date.now() - generationStartTime) / 1000).toFixed(2);
        console.log(`Image generated in ${generationTime} seconds`);
        
        // Show completion state briefly before hiding
        setTimeout(() => {
            document.getElementById('progress-container').classList.add('d-none');
            document.getElementById('generate-button').innerHTML = 'Generate';
            document.getElementById('generate-button').disabled = false;
        }, 500);
    }
}

async function generateImage() {
    if (state.isGenerating) return;

    // Initialize WebSocket if not already done
    if (!ws || ws.readyState !== WebSocket.OPEN) {
        initWebSocket();
    }
    
    // Validate form before generating
    if (!validateForm()) {
        console.error("Form is not valid.");
        return;
    }

    // Update UI to show loading state
    state.isGenerating = true;
    elements.generateBtn.disabled = true;
    elements.generateLoading.classList.remove('hidden');
    elements.generateText.textContent = 'Generating...';
    elements.emptyState.classList.add('hidden');
    elements.loadingState.classList.remove('hidden');
    elements.generationProgress.textContent = '0%';

    try {
        // Create form data
        const formData = new FormData();
        formData.append('prompt', elements.promptInput.value.trim());
        formData.append('negative_prompt', elements.negativePromptInput.value.trim());
        formData.append('steps', elements.stepsSlider.value);
        formData.append('guidance_scale', elements.guidanceScaleSlider.value);
        formData.append('seed', elements.seedInput.value);
        formData.append('output_type', elements.outputType.value);

        let apiUrl = '/api/generate';
        if (state.mode === 'image-to-image') {
            apiUrl = '/api/image-to-image';
            formData.append('file', state.uploadedImage);
            formData.append('strength', elements.strengthSlider.value);
        }

        // Add client ID to headers
        const headers = {
            'X-Client-ID': clientId
        };

        // Make API call
        const response = await fetch(apiUrl, {
            method: 'POST',
            headers: headers,
            body: formData
        });

        if (!response.ok) {
            const errorData = await response.json();
            throw new Error(errorData.detail || 'Failed to generate image');
        }

        const blob = await response.blob();
        const imageUrl = URL.createObjectURL(blob);
        state.generatedImagePath = imageUrl;

        // Update UI with generated image
        elements.generatedImage.src = imageUrl;
        elements.imagePreview.classList.remove('hidden');
        elements.truncatedPrompt.textContent = elements.promptInput.value.trim();
        
        const genTime = response.headers.get('X-Generation-Time');
        if (genTime) {
            elements.generationTime.textContent = `Generated in ${parseFloat(genTime).toFixed(2)}s`;
        }

    } catch (error) {
        console.error('Error generating image:', error);
        alert(`Error: ${error.message}`);
        elements.emptyState.classList.remove('hidden');
    } finally {
        // Reset UI
        state.isGenerating = false;
        elements.generateBtn.disabled = false;
        elements.generateLoading.classList.add('hidden');
        elements.generateText.textContent = 'Generate Image';
        elements.loadingState.classList.add('hidden');
        validateForm();
    }
}

// Global variables
let currentImage = null;
let currentPrompt = '';
let currentNegativePrompt = '';
let currentSeed = 42; // Default seed
let currentSteps = 30; // Default number of steps
let currentGuidanceScale = 7.5; // Default guidance scale
let ws = null;
let clientId = null;
let generationStartTime = 0;

function downloadImage() {
    if (!state.generatedImagePath) return;
    
    const link = document.createElement('a');
    link.href = state.generatedImagePath;
    link.download = `decor-ai-${Date.now()}.png`;
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
}

// Generate a quote PDF
async function generateQuote() {
    if (!state.generatedImagePath) return;
    
    try {
        // Create form data
        const formData = new FormData();
        formData.append('prompt', elements.promptInput.value.trim());
        formData.append('image_path', state.generatedImagePath);
        
        // Call the API to generate the quote
        const response = await fetch('/api/generate-quote', {
            method: 'POST',
            body: formData
        });
        
        if (!response.ok) {
            throw new Error('Failed to generate quote');
        }
        
        // Get the PDF blob
        const pdfBlob = await response.blob();
        const pdfUrl = URL.createObjectURL(pdfBlob);
        
        // Open the PDF in a new tab
        window.open(pdfUrl, '_blank');
    } catch (error) {
        console.error('Error generating quote:', error);
        alert('Failed to generate quote. Please try again.');
    }
}

// Update UI based on state
function updateUI() {
    // Set initial mode
    setMode(state.mode);
    
    // Update theme
    document.documentElement.classList.toggle('dark', state.darkMode);
    elements.lightIcon.classList.toggle('hidden', state.darkMode);
    elements.darkIcon.classList.toggle('hidden', !state.darkMode);
    
    // Update sample prompts visibility
    elements.samplePrompts.classList.toggle('hidden', !state.showSamples);
    
    // Update strength value
    updateStrengthValue();
    
    // Update steps and guidance scale labels
    updateStepsLabel();
    updateGuidanceScaleLabel();
    
    // Validate form
    validateForm();
}

// Initialize the app when the DOM is loaded
document.addEventListener('DOMContentLoaded', init);