document.addEventListener("DOMContentLoaded", () => {
    const fileInput = document.getElementById("fileInput");
    const uploadBtn = document.getElementById("uploadBtn");
    const welcomeText = document.getElementById("welcomeText");
    const uploadBox = document.getElementById("uploadBox");
    const questionInput = document.getElementById("questionInput");
    const askBtn = document.getElementById("askBtn");
    const chatContainer = document.getElementById("chatContainer");
    const loadingIndicator = document.getElementById("loadingIndicator");

    let documentLoaded = false;

    // Trigger File Picker
    uploadBtn.addEventListener("click", () => fileInput.click());

    // Handle File Upload
    fileInput.addEventListener("change", async () => {
        const file = fileInput.files[0];
        if (!file) return;

        welcomeText.innerText = "Indexing your document...";
        uploadBtn.disabled = true;

        const formData = new FormData();
        formData.append("file", file);

        try {
            const res = await fetch("http://127.0.0.1:8000/upload", {
                method: "POST",
                body: formData,
            });

            if (!res.ok) throw new Error("Upload failed");

            const data = await res.json();
            documentLoaded = true;

            // Update UI State
            uploadBox.style.display = "none";
            questionInput.disabled = false;
            askBtn.disabled = false;
            welcomeText.innerText = `📄 ${data.filename}`;
            
            addMessage("ai", `I've indexed ${data.pages} pages. What would you like to know?`);

        } catch (err) {
            console.error(err);
            welcomeText.innerText = "❌ Upload failed. Please check the backend.";
            uploadBtn.disabled = false;
        }
    });

    // Handle Asking Questions
    askBtn.addEventListener("click", async () => {
        const question = questionInput.value.trim();
        if (!question || !documentLoaded) return;

        // 1. Add User Bubble
        addMessage("user", question);
        questionInput.value = "";
        
        // 2. Show Loader
        loadingIndicator.className = "loader-show";

        try {
            const res = await fetch("http://127.0.0.1:8000/ask", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ question }),
            });

            const data = await res.json();
            
            // 3. Add AI Bubble
            addMessage("ai", data.answer);
        } catch (err) {
            addMessage("ai", "Sorry, I encountered an error processing that request.");
        } finally {
            loadingIndicator.className = "loader-hidden";
        }
    });

    // Helper to add chat bubbles
    function addMessage(sender, text) {
        const msgDiv = document.createElement("div");
        msgDiv.className = `message ${sender}-message`;
        msgDiv.innerText = text;
        chatContainer.appendChild(msgDiv);
        
        // Auto-scroll to bottom
        chatContainer.scrollTop = chatContainer.scrollHeight;
    }

    // Allow "Enter" key to send
    questionInput.addEventListener("keypress", (e) => {
        if (e.key === "Enter") askBtn.click();
    });
});