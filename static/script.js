function predictReview() {
    let reviewText = document.getElementById("reviewInput").value;

    if (reviewText.trim() === "") {
        alert("Please enter a review.");
        return;
    }

    fetch('/predict', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ review: reviewText })
    })
    .then(response => response.json())
    .then(data => {
        let resultDiv = document.getElementById("result");
        if (data.prediction) {
            resultDiv.innerHTML = `Prediction: <span class="${data.prediction.includes('Fake') ? 'fake' : 'original'}">${data.prediction}</span>`;
        } else {
            resultDiv.innerHTML = `<span class="error">Error: ${data.error}</span>`;
        }
    })
    .catch(error => {
        console.error("Error:", error);
        alert("Something went wrong. Please try again.");
    });
}
