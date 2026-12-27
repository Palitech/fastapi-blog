// Error message extraction from API response

export function getErrorMessage(error) {
    if (typeof error.detail === 'string') {
        return error.detail;
    } else if (Array.isArray(error.detail)) {
        return error.detail.map((err) => err.msg).join(', ');
    }
    return 'An error occurred. Please try again.';
}

// Show a Modal by ID
export function showModal(modalId) {
    const modal = tabler.Modal.getOrCreateInstance(
        document.getElementById(modalId)
    );
    modal.show();
    return modal;
}

// Hide a Modal by ID
export function hideModal(modalId) {
    const modal = tabler.Modal.getInstance(document.getElementById(modalId));
    if (modal) {
        modal.hide();
    }
}

// Show an error and block the form while a field is longer than its data-max-length.
// The maxlength attribute would cut off pasted text without telling the user
export function enforceMaxLength(input) {
    const max = Number(input.dataset.maxLength);
    const feedback = input.parentElement.querySelector('.invalid-feedback');

    input.addEventListener('input', () => {
        // Spreading counts an emoji as one character, like the API does
        const length = [...input.value].length;
        const message =
            length > max ? `Must be ${max} characters or fewer. You have ${length}.` : '';
        feedback.textContent = message;
        input.classList.toggle('is-invalid', message !== '');
        input.setCustomValidity(message);
    });
}

// Makes text safe to put inside HTML, so a post or username can't run scripts.
// innerHTML escapes <, > and &. Quotes need escaping too, or text could break out of an attribute
export function escapeHtml(text) {
    const div = document.createElement("div");
    div.textContent = text;
    return div.innerHTML.replaceAll('"', "&quot;").replaceAll("'", "&#39;");
}

// Date formatting to match server's strftime("%B %d, %Y")
export function formatDate(dateString) {
    const date = new Date(dateString);
    return date.toLocaleDateString("en-US", {
        year: "numeric",
        month: "long",
        day: "2-digit",
    });
}
