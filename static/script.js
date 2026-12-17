
const form = document.getElementById("ppt-form");
const button = document.getElementById("generate-btn");
const status = document.getElementById("status");

form.addEventListener("submit", async (event) => {
    event.preventDefault();

    const topic = document.getElementById("topic").value.trim();
    const slideCount = Number(
        document.getElementById("slide-count").value
    );

    if (topic.length < 3) {
        status.textContent = "Please enter a longer topic.";
        return;
    }

    button.disabled = true;
    button.textContent = "Generating...";
    status.textContent = "Creating your presentation. Please wait.";

    try {
        const response = await fetch("/generate", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                topic: topic,
                slide_count: slideCount
            })
        });

        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.detail || "Generation failed.");
        }

        const blob = await response.blob();
        const url = URL.createObjectURL(blob);
        const link = document.createElement("a");

        link.href = url;
        link.download = "presentation.pptx";
        document.body.appendChild(link);
        link.click();
        link.remove();

        URL.revokeObjectURL(url);
        status.textContent = "Your presentation is ready.";
    } catch (error) {
        status.textContent = error.message;
    } finally {
        button.disabled = false;
        button.textContent = "Generate PowerPoint";
    }
});
