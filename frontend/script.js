const input = document.getElementById("review-input");
const button = document.getElementById("predict-btn");
const resultDiv = document.getElementById("result");
const positiveFill = document.getElementById("positive-fill");
const negativeFill = document.getElementById("negative-fill");

button.addEventListener("click", async () => {
    const review = input.value.trim();
    if (!review) {
        resultDiv.textContent = "Please enter a review!";
        positiveFill.style.width = "0%";
        negativeFill.style.width = "0%";
        positiveFill.textContent = "0%";
        negativeFill.textContent = "0%";
        return;
    }
    

    resultDiv.textContent = "Analyzing...";
    positiveFill.style.width = "0%";
    negativeFill.style.width = "0%";
    positiveFill.textContent = "0%";
    negativeFill.textContent = "0%";

    try {
        const response = await fetch("http://127.0.0.1:5000/predict", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ review })
        });

        const data = await response.json();
        
        // Show sentiment
        resultDiv.textContent = `Sentiment: ${data.sentiment}`;

        // Update dual confidence bars
        const positive = data.sentiment === "positive" ? data.confidence : 100 - data.confidence;
        const negative = 100 - positive;

        positiveFill.style.width = `${positive}%`;
        positiveFill.textContent = `${positive}%`;

        negativeFill.style.width = `${negative}%`;
        negativeFill.textContent = `${negative}%`;

    } catch (err) {
        console.error(err);
        resultDiv.textContent = "Error connecting to server.";
        positiveFill.style.width = "0%";
        negativeFill.style.width = "0%";
        positiveFill.textContent = "0%";
        negativeFill.textContent = "0%";
    }
    
});