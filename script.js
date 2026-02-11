document.getElementById("uploadForm").addEventListener("submit", async (event) => {
    event.preventDefault();

    const fileInput = document.getElementById("audioFile");
    const file = fileInput.files[0];

    if (!file) {
        alert("Please select an audio file.");
        return;
    }

    const formData = new FormData();
    formData.append("audio", file);

    // Display a loading message
    const resultSection = document.getElementById("transcription-section");
    const resultPre = document.getElementById("transcriptionResult");
    resultSection.classList.remove("hidden");
    resultPre.textContent = "Transcribing... Please wait.";

    try {
        const response = await fetch("http://127.0.0.1:5000/transcribe", {
            method: "POST",
            body: formData,
        });

        const data = await response.json();
        resultPre.textContent = data.transcription;
    } catch (error) {
        resultPre.textContent = "An error occurred during transcription.";
        console.error(error);
    }
});
