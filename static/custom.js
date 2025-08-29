window.addEventListener('DOMContentLoaded', function() {
    document.querySelectorAll('.login-container, .todo-container, .contact-section').forEach(function(el) {
        el.style.opacity = 0;
        setTimeout(function() {
            el.style.transition = 'opacity 1s';
            el.style.opacity = 1;
        }, 100);
    });
});

