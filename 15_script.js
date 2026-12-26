// Function to analyze a campus notice

// async will make ur function asynchronus,await wait for a asynchronus func,fetch send http req to fast api,json.stringfy converrts js object into json,response.json-reads the api json req,doc.getlebyID- it acces an html element, text content - it display text to on the web page for each loops trough database 
async function analyzeNotice() {

    // Read the message entered by the user
    const message = document.getElementById("message").value.trim();

    const button = document.getElementById("analyzeButton");
    const status = document.getElementById("status");

    // Check whether message is empty
    if (message === "") {
        alert("Please enter a campus notice.");
        return;
    }

    // Display loading status
    button.disabled = true;
    button.textContent = "Analyzing...";
    status.className = "";
    status.textContent = "Analyzing notice...";

    document.getElementById("result").hidden = true;

    try {

        // Send POST request to FastAPI
        const response = await fetch("/analyze", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                message: message
            })
        });

        // Check API response
        if (!response.ok) {
            throw new Error("Unable to analyze notice.");
        }

        // Convert JSON response into JavaScript object
        const data = await response.json();

        // Display analysis section
        document.getElementById("result").hidden = false;

        // Display prediction
        const prediction = document.getElementById("prediction");

        prediction.textContent = data.prediction.toUpperCase();

        prediction.className = "badge " +
            (data.prediction === "review" ? "review" : "routine");

        // Display routine probability
        document.getElementById("routineProbability").textContent =
            (data.routine_probability * 100).toFixed(2) + "%";

        // Display review probability
        document.getElementById("reviewProbability").textContent =
            (data.review_probability * 100).toFixed(2) + "%";

        // Display Ollama explanation
        document.getElementById("explanation").textContent =
            data.explanation;

        // Display database confirmation
        document.getElementById("savedStatus").textContent =
            "Saved to SQL Server. Notice ID: " + data.notice_id;

        status.textContent = "Analysis completed successfully.";

        // Refresh database history
        await loadNotices();

    } catch (error) {

        status.className = "error";
        status.textContent = error.message;

    } finally {

        // Enable button after processing
        button.disabled = false;
        button.textContent = "Analyze Notice";
    }
}


// Function to retrieve saved notices
async function loadNotices() {

    const status = document.getElementById("historyStatus");

    try {

        status.className = "";
        status.textContent = "Loading history...";

        // Send GET request to FastAPI
        const response = await fetch("/notices");

        if (!response.ok) {
            throw new Error("Unable to retrieve notice history.");
        }

        // Convert response into JSON
        const data = await response.json();

        // Select HTML table
        const table = document.getElementById("noticeTable");

        // Clear previous records
        table.textContent = "";

        // Loop through SQL Server records
        data.forEach(notice => {

            // Create a new table row
            const row = table.insertRow();

            const values = [
                notice.notice_id,
                notice.message,
                notice.prediction,
                notice.review_probability == null
                    ? "--"
                    : (notice.review_probability * 100).toFixed(2) + "%",
                notice.review_status
            ];

            // Insert each value into the row
            values.forEach(value => {

                const cell = row.insertCell();

                cell.textContent = value ?? "--";
            });
        });

        status.textContent = data.length + " records retrieved.";

    } catch (error) {

        status.className = "error";
        status.textContent = error.message;
    }
}


// Automatically load history when webpage opens
loadNotices();