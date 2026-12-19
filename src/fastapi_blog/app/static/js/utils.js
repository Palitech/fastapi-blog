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