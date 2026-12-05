
function formatUptime(seconds) {
    const hours = Math.floor(seconds / 3600);
    const minutes = Math.floor((seconds % 3600) / 60);
    const secs = seconds % 60;

    return `${hours}h ${minutes}m ${secs}s`;
}

async function updateMetrics() {
    const status = document.getElementById("status");

    try {
        const response = await fetch("/api/metrics");

        if (!response.ok) {
            throw new Error("API unavailable");
        }

        const data = await response.json();

        document.getElementById("cpu").textContent = data.cpu + "%";
        document.getElementById("memory").textContent = data.memory + "%";
        document.getElementById("disk").textContent = data.disk + "%";

        document.getElementById("cpu-bar").value = data.cpu;
        document.getElementById("memory-bar").value = data.memory;
        document.getElementById("disk-bar").value = data.disk;

        document.getElementById("uptime").textContent =
            formatUptime(data.uptime);

        document.getElementById("updated").textContent =
            new Date().toLocaleTimeString();

        status.textContent = "● Online";
        status.style.color = "#4ade80";

    } catch (error) {
        status.textContent = "● Offline";
        status.style.color = "#f87171";
        console.error(error);
    }
}

async function loadSystemInfo() {
    try {
        const response = await fetch("/api/system");

        if (!response.ok) {
            throw new Error("System API unavailable");
        }

        const data = await response.json();

        document.getElementById("hostname").textContent = data.hostname;
        document.getElementById("os").textContent = data.os;
        document.getElementById("python").textContent = data.python_version;

    } catch (error) {
        console.error(error);
    }
}

updateMetrics();
loadSystemInfo();

setInterval(updateMetrics, 3000);
