
const canvas = document.getElementById("testCanvas");
const ctx = canvas.getContext("2d");
const status = document.getElementById("status");
const logs = document.getElementById("logs");

let active = false;
let balance = 0;
let lastStep = -1;
let actionCount = 0;
let circuitOpen = false;
let failureCount = 0;

function log(message) {
    logs.textContent += message + "\n";
}

function draw() {
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    ctx.fillStyle = active ? "#16a34a" : "#64748b";
    ctx.fillRect(0, 0, canvas.width, canvas.height);

    ctx.fillStyle = "#ffffff";
    ctx.font = "24px Arial";
    ctx.fillText(active ? `ACTIVE | Balance: ${balance}` : "LOADING", 30, 60);

    ctx.fillStyle = "#facc15";
    ctx.fillRect(100 + actionCount * 15, 120, 60, 60);

    requestAnimationFrame(draw);
}

draw();

function handleUpdate(data) {
    if (circuitOpen) return;

    if (data.step <= lastStep) {
        failureCount++;
        log("STALE FRAME REJECTED");

        if (failureCount >= 3) {
            circuitOpen = true;
            log("CIRCUIT BREAKER OPEN");
        }
        return;
    }

    lastStep = data.step;

    if (data.corrupted || !Number.isFinite(Number(data.balance))) {
        active = false;
        status.textContent = "STRUCTURED ERROR: Invalid balance state";
        log("ERROR BOUNDARY: Invalid numeric balance rejected");
        return;
    }

    failureCount = 0;
    balance = Number(data.balance);
    active = true;
    status.textContent = `ACTIVE | Update ${data.step}`;
    log(`WebSocket update received: ${data.step}`);
}

const socket = new WebSocket(`ws://${location.host}/ws`);

socket.addEventListener("open", () => log("WebSocket connected"));

socket.addEventListener("message", event => {
    try {
        handleUpdate(JSON.parse(event.data));
    } catch (error) {
        status.textContent = "STRUCTURED ERROR: Invalid message";
        log(error.message);
    }
});

socket.addEventListener("close", () => log("WebSocket disconnected"));

document.getElementById("hoverTarget").addEventListener("mouseenter", () => {
    log("ACTION: HOVER");
});

document.getElementById("dragTarget").addEventListener("pointerdown", event => {
    const startX = event.clientX;
    const move = moveEvent => {
        if (Math.abs(moveEvent.clientX - startX) >= 15) {
            actionCount++;
            log("ACTION: DRAG 15PX");
            window.removeEventListener("pointermove", move);
        }
    };
    window.addEventListener("pointermove", move);
});

document.getElementById("actionTarget").addEventListener("click", () => {
    log("ACTION: CLICK");
});
