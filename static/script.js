document.addEventListener("DOMContentLoaded", () => {
    // Gentle fade-in for main content
    const mainContent = document.querySelector("main");
    if (mainContent) {
        mainContent.style.opacity = 0;
        mainContent.style.transition = "opacity 0.4s ease-in-out";
        setTimeout(() => { mainContent.style.opacity = 1; }, 50);
    }

    // Keep-alive mechanism to prevent Render cold starts
    // Pings the backend every 5 minutes while the app is open
    setInterval(() => {
        fetch('/keep-alive')
            .then(response => response.json())
            .then(data => console.log('Keep-alive ping:', data.message))
            .catch(err => console.error('Keep-alive error:', err));
    }, 5 * 60 * 1000); // 5 minutes in milliseconds
});
