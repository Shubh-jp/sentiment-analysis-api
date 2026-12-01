// Get HTML Elements
const clearBtn = document.getElementById("clearBtn");
const reviewInput = document.getElementById("reviewInput");
const analyzeBtn = document.getElementById("analyzeBtn");

const result = document.getElementById("result");
const sentimentLabel = document.getElementById("sentimentLabel");
const resultDescription = document.getElementById("resultDescription");
const confidenceScore = document.getElementById("confidenceScore");
const charCount = document.getElementById("charCount");


// Loading Spinner Styling
const spinnerStyle = document.createElement("style");

spinnerStyle.textContent = `
    .loading-spinner {
        display: inline-block;
        width: 16px;
        height: 16px;
        border: 3px solid rgba(255,255,255,0.3);
        border-top-color: white;
        border-radius: 50%;
        animation: spin 0.7s linear infinite;
        vertical-align: middle;
        margin-right: 8px;
    }

    @keyframes spin {
        to {
            transform: rotate(360deg);
        }
    }
`;

document.head.appendChild(spinnerStyle);


// Character Counter
reviewInput.addEventListener("input", () => {
    charCount.textContent = `${reviewInput.value.length} characters`;
});


// Analyze Sentiment
analyzeBtn.addEventListener("click", async () => {

    const review = reviewInput.value.trim();

    if (!review) {
        alert("Please enter a movie review first!");
        return;
    }

    // Start Loading
    analyzeBtn.disabled = true;
    clearBtn.disabled = true;

    analyzeBtn.innerHTML =
        '<span class="loading-spinner"></span> Analyzing...';

    result.classList.add("hidden");

    try {

        const response = await fetch("http://127.0.0.1:8000/predict", {
            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                review: review
            })
        });

        if (!response.ok) {
            throw new Error("Something went wrong!");
        }

        const data = await response.json();
        // Keep loading animation visible for at least 800ms
        await new Promise(resolve => setTimeout(resolve, 800));

        // Show Result
        result.classList.remove("hidden");

        sentimentLabel.textContent = data.sentiment;

        if (data.sentiment === "Positive") {

            sentimentLabel.className = "positive";

            resultDescription.textContent =
                "This review expresses a positive opinion.";

        } else {

            sentimentLabel.className = "negative";

            resultDescription.textContent =
                "This review expresses a negative opinion.";

        }

        confidenceScore.textContent =
            `Model Confidence: ${data.confidence}%`;

    }

    catch (error) {

        alert("Unable to connect to the server. Please check whether FastAPI is running.");

        console.error(error);

    }

    finally {

        // Stop Loading
        analyzeBtn.disabled = false;
        clearBtn.disabled = false;

        analyzeBtn.textContent = "Analyze Sentiment";

    }

});


// Clear Review
clearBtn.addEventListener("click", () => {

    reviewInput.value = "";

    charCount.textContent = "0 characters";

    result.classList.add("hidden");

    sentimentLabel.textContent = "";
    resultDescription.textContent = "";
    confidenceScore.textContent = "";

});