async function predict() {
    const symptom = document.getElementById("symptom").value.trim();

    if (!symptom) {
        alert("Please enter your symptoms!");
        return;
    }

    try {
        const response = await fetch("http://127.0.0.1:5000/predict", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ symptom: symptom })
        });

        const data = await response.json();

        if (data.error) {
            document.getElementById("result").innerText = "Error: " + data.error;
            return;
        }

        const output = `Prediction: ${data.disease} | Risk: ${data.risk}%`;
        document.getElementById("result").innerText = output;

        // Save for dashboard
        localStorage.setItem("disease", data.disease);
        localStorage.setItem("risk", data.risk);

    } catch (err) {
        console.error(err);
        document.getElementById("result").innerText = "Server not reachable!";
    }
}