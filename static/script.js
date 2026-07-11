const themeToggle = document.getElementById("themeToggle");
themeToggle.addEventListener("change", () => {
    document.body.classList.toggle("light");
});

predictBtn.addEventListener("click", async () => {

    try {

        const response = await fetch("/predict", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                fault_id: document.getElementById("faultId").value,
                location: document.getElementById("location").value,
                voltage: document.getElementById("voltage").value,
                current: document.getElementById("current").value,
                power_load: document.getElementById("powerload").value,
                temperature: document.getElementById("temperature").value,
                wind_speed: document.getElementById("windspeed").value,
                weather: document.getElementById("weather").value,
                maintenance: document.getElementById("maintenance").value,
                health: document.getElementById("health").value,
                duration: document.getElementById("duration").value,
                downtime: document.getElementById("downtime").value
            })
        });

        const data = await response.json();

        console.log(data);

        document.getElementById("faultType").innerHTML =
            data.predicted_fault;

        document.getElementById("bar1").style.width =
            data.confidence["Line Breakage"] + "%";

        document.getElementById("bar2").style.width =
            data.confidence["Transformer Failure"] + "%";

        document.getElementById("bar3").style.width =
            data.confidence["Overheating"] + "%";

        document.getElementById("score1").innerText =
            data.confidence["Line Breakage"] + "%";

        document.getElementById("score2").innerText =
            data.confidence["Overheating"] + "%";

        document.getElementById("score3").innerText =
            data.confidence["Transformer Failure"] + "%";

    } catch (err) {
    console.error("ERROR:", err);

    if(err.stack){
        console.error(err.stack);
    }
    alert(err);
}

});