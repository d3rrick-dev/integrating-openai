document.getElementById('ai-form').addEventListener('submit', async function(e) {
    e.preventDefault();

    const textInput = document.getElementById('input-text').value;
    const submitBtn = document.getElementById('submit-btn');
    const btnSpinner = document.getElementById('btn-spinner');
    const btnText = document.getElementById('btn-text');
    const errorDisplay = document.getElementById('error-display');
    const outputDisplay = document.getElementById('output-display');

    errorDisplay.style.display = 'none';
    errorDisplay.textContent = '';
    outputDisplay.style.display = 'none';
    outputDisplay.textContent = '';

    if (!textInput.trim()) {
        errorDisplay.textContent = 'Please enter some text before submitting.';
        errorDisplay.style.display = 'block';
        return;
    }

    submitBtn.disabled = true;
    btnSpinner.style.display = 'inline-block';
    btnText.textContent = 'Processing...';

    try {
        const response = await fetch('/api/generate', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ text: textInput })
        });

        const result = await response.json();

        if (response.ok && result.success) {
            outputDisplay.textContent = result.data;
            outputDisplay.style.display = 'block';
        } else {
            throw new Error(result.error || 'An unexpected server error occurred.');
        }

    } catch (error) {
        errorDisplay.textContent = error.message === 'Failed to fetch' 
            ? 'Network error: Unable to connect to the backend server.' 
            : error.message;
        errorDisplay.style.display = 'block';
    } finally {
        submitBtn.disabled = false;
        btnSpinner.style.display = 'none';
        btnText.textContent = 'Generate';
    }
});