// Research LLM Frontend Logic

let selectedFiles = [];
let docxData = null;

// DOM Elements
const uploadArea = document.getElementById('uploadArea');
const fileInput = document.getElementById('fileInput');
const fileList = document.getElementById('fileList');
const analyzeBtn = document.getElementById('analyzeBtn');
const progressContainer = document.getElementById('progressContainer');
const progressFill = document.getElementById('progressFill');
const progressMessage = document.getElementById('progressMessage');
const resultContainer = document.getElementById('resultContainer');
const resultMessage = document.getElementById('resultMessage');
const downloadDocxBtn = document.getElementById('downloadDocxBtn');
const errorContainer = document.getElementById('errorContainer');
const errorMessage = document.getElementById('errorMessage');

// Upload area click
uploadArea.addEventListener('click', () => {
    fileInput.click();
});

// File input change
fileInput.addEventListener('change', (e) => {
    handleFiles(e.target.files);
});

// Drag and drop
uploadArea.addEventListener('dragover', (e) => {
    e.preventDefault();
    uploadArea.classList.add('dragover');
});

uploadArea.addEventListener('dragleave', () => {
    uploadArea.classList.remove('dragover');
});

uploadArea.addEventListener('drop', (e) => {
    e.preventDefault();
    uploadArea.classList.remove('dragover');
    handleFiles(e.dataTransfer.files);
});

// Handle file selection
function handleFiles(files) {
    const newFiles = Array.from(files).filter(file => {
        // Check if PDF
        if (!file.name.toLowerCase().endsWith('.pdf')) {
            showError(`${file.name} is not a PDF file. Only PDF files are supported.`);
            return false;
        }
        // Check if already added
        if (selectedFiles.some(f => f.name === file.name)) {
            return false;
        }
        return true;
    });

    selectedFiles = [...selectedFiles, ...newFiles];
    updateFileList();
    updateAnalyzeButton();
}

// Update file list display
function updateFileList() {
    if (selectedFiles.length === 0) {
        fileList.innerHTML = '';
        return;
    }

    fileList.innerHTML = selectedFiles.map((file, index) => `
        <div class="file-item">
            <div>
                <span class="file-name">${file.name}</span>
                <span class="file-size">(${formatFileSize(file.size)})</span>
            </div>
            <button class="remove-btn" onclick="removeFile(${index})">Remove</button>
        </div>
    `).join('');
}

// Remove file
function removeFile(index) {
    selectedFiles.splice(index, 1);
    updateFileList();
    updateAnalyzeButton();
}

// Format file size
function formatFileSize(bytes) {
    if (bytes < 1024) return bytes + ' B';
    if (bytes < 1024 * 1024) return (bytes / 1024).toFixed(1) + ' KB';
    return (bytes / (1024 * 1024)).toFixed(1) + ' MB';
}

// Update analyze button state
function updateAnalyzeButton() {
    analyzeBtn.disabled = selectedFiles.length === 0;
}

// Analyze papers
analyzeBtn.addEventListener('click', async () => {
    if (selectedFiles.length === 0) return;

    // Hide previous results/errors
    resultContainer.classList.remove('active');
    errorContainer.classList.remove('active');
    
    // Show progress
    progressContainer.classList.add('active');
    progressFill.style.width = '0%';
    progressFill.textContent = '0%';
    progressMessage.textContent = 'Starting analysis...';

    // Disable button
    analyzeBtn.disabled = true;

    // Create FormData
    const formData = new FormData();
    selectedFiles.forEach(file => {
        formData.append('files', file);
    });

    try {
        // Start SSE connection
        const response = await fetch('/api/analyze', {
            method: 'POST',
            body: formData
        });

        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.message || 'Analysis failed');
        }

        // Read SSE stream
        const reader = response.body.getReader();
        const decoder = new TextDecoder();
        let buffer = '';

        while (true) {
            const { done, value } = await reader.read();
            if (done) break;

            buffer += decoder.decode(value, { stream: true });
            const events = buffer.split('\n\n');
            buffer = events.pop(); // Keep incomplete event in buffer

            for (const event of events) {
                if (!event.trim()) continue;
                
                const lines = event.split('\n');
                let eventType = 'message';
                let data = null;
                
                for (const line of lines) {
                    if (line.startsWith('event:')) {
                        eventType = line.substring(6).trim();
                    } else if (line.startsWith('data:')) {
                        try {
                            data = JSON.parse(line.substring(5).trim());
                        } catch (e) {
                            console.error('Failed to parse SSE data:', line);
                        }
                    }
                }
                
                if (data) {
                    if (eventType === 'progress') {
                        handleProgress(data);
                    } else if (eventType === 'complete') {
                        handleComplete(data);
                    } else if (eventType === 'error') {
                        handleError(data);
                    }
                }
            }
        }

    } catch (error) {
        console.error('Error:', error);
        showError(error.message || 'An error occurred during analysis');
        progressContainer.classList.remove('active');
        analyzeBtn.disabled = false;
    }
});

// Handle progress update
function handleProgress(data) {
    const percentage = data.percentage || Math.round((data.current_step / data.total_steps) * 100);
    progressFill.style.width = percentage + '%';
    progressFill.textContent = percentage + '%';
    progressMessage.textContent = data.message;
}

// Handle completion
function handleComplete(data) {
    progressContainer.classList.remove('active');
    resultContainer.classList.add('active');
    
    resultMessage.textContent = data.message;
    docxData = data.docx_data;
    
    // Enable download button
    downloadDocxBtn.onclick = () => downloadReport(data.docx_filename, docxData, 'docx');
    
    // Reset for new analysis
    setTimeout(() => {
        analyzeBtn.disabled = false;
    }, 1000);
}

// Handle error
function handleError(data) {
    progressContainer.classList.remove('active');
    showError(data.message || 'An error occurred during analysis');
    analyzeBtn.disabled = false;
}

// Show error
function showError(message) {
    errorContainer.classList.add('active');
    errorMessage.textContent = message;
    
    setTimeout(() => {
        errorContainer.classList.remove('active');
    }, 5000);
}

// Download report
function downloadReport(filename, data, type) {
    if (!data) return;

    // Decode base64
    const binaryString = atob(data);
    const bytes = new Uint8Array(binaryString.length);
    for (let i = 0; i < binaryString.length; i++) {
        bytes[i] = binaryString.charCodeAt(i);
    }

    // Create blob and download
    let mimeType;
    if (type === 'docx') {
        mimeType = 'application/vnd.openxmlformats-officedocument.wordprocessingml.document';
    } else if (type === 'pptx') {
        mimeType = 'application/vnd.openxmlformats-officedocument.presentationml.presentation';
    }
    
    const blob = new Blob([bytes], { type: mimeType });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = filename;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
}
