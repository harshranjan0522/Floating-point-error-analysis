const BASE_URL = "http://127.0.0.1:5000";

function analyze() {
    const a = document.getElementById("a").value;
    const b = document.getElementById("b").value;
    const operation = document.getElementById("operation").value;

    fetch(`${BASE_URL}/analyze`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ a, b, operation })
    })
    .then(res => res.json())
    .then(data => {
        document.getElementById("output").innerText =
            JSON.stringify(data, null, 2);
    });
}

function accumulate() {
    const value = document.getElementById("value").value;
    const iterations = document.getElementById("iterations").value;

    fetch(`${BASE_URL}/accumulate`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ value, iterations })
    })
    .then(res => res.json())
    .then(data => {
        plotGraph(data.iterations, data.errors);
    });
}