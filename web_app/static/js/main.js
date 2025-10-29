// Main JavaScript for APK Malware Detector

// Handle file upload drag and drop
document.addEventListener('DOMContentLoaded', function() {
    const uploadArea = document.getElementById('upload-area');
    const fileInput = document.getElementById('apk_file');
    
    if (uploadArea && fileInput) {
        // Prevent default drag behaviors
        ['dragenter', 'dragover', 'dragleave', 'drop'].forEach(eventName => {
            uploadArea.addEventListener(eventName, preventDefaults, false);
            document.body.addEventListener(eventName, preventDefaults, false);
        });
        
        // Highlight drop area when item is dragged over it
        ['dragenter', 'dragover'].forEach(eventName => {
            uploadArea.addEventListener(eventName, highlight, false);
        });
        
        ['dragleave', 'drop'].forEach(eventName => {
            uploadArea.addEventListener(eventName, unhighlight, false);
        });
        
        // Handle dropped files
        uploadArea.addEventListener('drop', handleDrop, false);
        
        // Handle file input change
        fileInput.addEventListener('change', handleFiles, false);
    }
    
    // Prevent default drag behaviors
    function preventDefaults(e) {
        e.preventDefault();
        e.stopPropagation();
    }
    
    // Highlight drop area
    function highlight(e) {
        uploadArea.classList.add('active');
    }
    
    // Unhighlight drop area
    function unhighlight(e) {
        uploadArea.classList.remove('active');
    }
    
    // Handle dropped files
    function handleDrop(e) {
        const dt = e.dataTransfer;
        const files = dt.files;
        handleFiles(files);
    }
    
    // Handle selected files
    function handleFiles(files) {
        if (files instanceof FileList) {
            // Check if file is APK
            const file = files[0];
            if (file && file.name.endsWith('.apk')) {
                // Update file input
                fileInput.files = files;
                
                // Update UI
                const fileName = document.getElementById('file-name');
                if (fileName) {
                    fileName.textContent = file.name;
                }
                
                // Hide upload area and show file info
                const uploadContent = document.querySelector('.upload-content');
                const fileInfo = document.querySelector('.file-info');
                if (uploadContent && fileInfo) {
                    uploadContent.style.display = 'none';
                    fileInfo.style.display = 'block';
                }
            } else {
                alert('Please select a valid APK file.');
            }
        }
    }
});

// Form validation
function validateForm() {
    const fileInput = document.getElementById('apk_file');
    const termsCheckbox = document.getElementById('terms');
    
    if (!fileInput.files || fileInput.files.length === 0) {
        alert('Please select an APK file to analyze.');
        return false;
    }
    
    if (!termsCheckbox.checked) {
        alert('Please agree to the terms of service.');
        return false;
    }
    
    // Show loading state
    const submitBtn = document.querySelector('button[type="submit"]');
    if (submitBtn) {
        submitBtn.innerHTML = '<span class="spinner-border spinner-border-sm me-2" role="status" aria-hidden="true"></span>Analyzing...';
        submitBtn.disabled = true;
    }
    
    return true;
}

// Copy to clipboard functionality
function copyToClipboard(text, button) {
    navigator.clipboard.writeText(text).then(() => {
        // Show feedback
        const originalText = button.innerHTML;
        button.innerHTML = '<i class="bi bi-check-circle-fill me-1"></i>Copied!';
        setTimeout(() => {
            button.innerHTML = originalText;
        }, 2000);
    }).catch(err => {
        console.error('Failed to copy: ', err);
    });
}

// Format date for display
function formatDate(dateString) {
    const options = { year: 'numeric', month: 'short', day: 'numeric', hour: '2-digit', minute: '2-digit' };
    return new Date(dateString).toLocaleDateString(undefined, options);
}

// Initialize tooltips
document.addEventListener('DOMContentLoaded', function () {
    var tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    var tooltipList = tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
});