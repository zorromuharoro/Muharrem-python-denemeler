const canvas = document.getElementById('simulationCanvas');
const ctx = canvas.getContext('2d');

let width = canvas.width = window.innerWidth;
let height = canvas.height = window.innerHeight;

let stars = [];
let blackHoles = [];
let scale = 1;
let offsetX = 0;
let offsetY = 0;

let starCount = 10000;
let blackHoleCount = 1;
let blackHoleStrength = 5;

let consumedStars = 0;
let lastTime = 0;
let fps = 0;

const themes = {
    classic: { starColor: [220, 220, 220], blackHoleColor: [0, 0, 0], accretionDiskColor: [255, 100, 0] },
    neon: { starColor: [0, 255, 255], blackHoleColor: [255, 0, 255], accretionDiskColor: [0, 255, 0] },
    pastel: { starColor: [255, 204, 204], blackHoleColor: [204, 255, 204], accretionDiskColor: [204, 204, 255] }
};

let currentTheme = 'classic';

const sound = new Howl({
    src: ['https://example.com/black-hole-sound.mp3'],
    loop: true,
    volume: 0.5
});

class Star {
    constructor() {
        this.reset();
    }

    reset() {
        this.x = Math.random() * width - width / 2;
        this.y = Math.random() * height - height / 2;
        this.z = Math.random() * width;
        this.size = Math.random() * 2 + 1;
        this.speed = Math.random() * 0.5 + 0.5;
    }

    update(blackHoles) {
        for (const blackHole of blackHoles) {
            const dx = blackHole.x - this.x;
            const dy = blackHole.y - this.y;
            const dist = Math.sqrt(dx * dx + dy * dy);

            if (dist < blackHole.radius) {
                this.reset();
                consumedStars++;
            } else {
                const force = (blackHoleStrength * blackHole.mass) / (dist * dist);
                this.x += dx * force * this.speed;
                this.y += dy * force * this.speed;
            }
        }

        this.z -= this.speed;

        if (this.z <= 0) {
            this.reset();
        }
    }

    draw(context) {
        const x = (this.x / this.z) * scale * width + width / 2 + offsetX;
        const y = (this.y / this.z) * scale * height + height / 2 + offsetY;
        const r = this.size * (1 - this.z / width) * scale;

        context.beginPath();
        context.arc(x, y, r, 0, 2 * Math.PI);
        context.fillStyle = `rgba(${themes[currentTheme].starColor.join(',')}, ${1 - this.z / width})`;
        context.fill();
    }
}

class BlackHole {
    constructor(x, y, mass) {
        this.x = x;
        this.y = y;
        this.mass = mass;
        this.radius = 50 * Math.sqrt(mass);
        this.rotationSpeed = Math.random() * 0.02 + 0.01;
        this.rotation = 0;
    }

    draw(context) {
        const x = this.x * scale + width / 2 + offsetX;
        const y = this.y * scale + height / 2 + offsetY;

        // Accretion disk
        context.save();
        context.translate(x, y);
        context.rotate(this.rotation);

        const gradient = context.createRadialGradient(0, 0, this.radius * 0.8, 0, 0, this.radius * 2);
        gradient.addColorStop(0, `rgba(${themes[currentTheme].accretionDiskColor.join(',')}, 0)`);
        gradient.addColorStop(0.5, `rgba(${themes[currentTheme].accretionDiskColor.join(',')}, 0.8)`);
        gradient.addColorStop(1, `rgba(${themes[currentTheme].accretionDiskColor.join(',')}, 0)`);

        context.beginPath();
        context.arc(0, 0, this.radius * 2, 0, 2 * Math.PI);
        context.fillStyle = gradient;
        context.fill();

        context.restore();

        // Black hole
        const blackHoleGradient = context.createRadialGradient(x, y, 0, x, y, this.radius);
        blackHoleGradient.addColorStop(0, `rgba(${themes[currentTheme].blackHoleColor.join(',')}, 1)`);
        blackHoleGradient.addColorStop(1, `rgba(${themes[currentTheme].blackHoleColor.join(',')}, 0)`);

        context.beginPath();
        context.arc(x, y, this.radius, 0, 2 * Math.PI);
        context.fillStyle = blackHoleGradient;
        context.fill();

        this.rotation += this.rotationSpeed;
    }
}

function createStars() {
    stars = [];
    for (let i = 0; i < starCount; i++) {
        stars.push(new Star());
    }
}

function createBlackHoles() {
    blackHoles = [];
    for (let i = 0; i < blackHoleCount; i++) {
        const x = (Math.random() - 0.5) * width;
        const y = (Math.random() - 0.5) * height;
        const mass = Math.random() * 0.5 + 0.5;
        blackHoles.push(new BlackHole(x, y, mass));
    }
}

function handleResize() {
    width = canvas.width = window.innerWidth;
    height = canvas.height = window.innerHeight;
}

let isMouseDown = false;
let lastMouseX, lastMouseY;

canvas.addEventListener('mousedown', (e) => {
    isMouseDown = true;
    lastMouseX = e.clientX;
    lastMouseY = e.clientY;
});

canvas.addEventListener('mouseup', () => {
    isMouseDown = false;
});

canvas.addEventListener('mousemove', (e) => {
    if (isMouseDown) {
        const dx = e.clientX - lastMouseX;
        const dy = e.clientY - lastMouseY;
        offsetX += dx;
        offsetY += dy;
        lastMouseX = e.clientX;
        lastMouseY = e.clientY;
    }
});

canvas.addEventListener('wheel', (e) => {
    e.preventDefault();
    scale *= e.deltaY > 0 ? 0.9 : 1.1;
    scale = Math.max(0.1, Math.min(scale, 5));
});

window.addEventListener('resize', handleResize);

// Control panel functions
document.getElementById('blackHoleCount').addEventListener('change', (e) => {
    blackHoleCount = parseInt(e.target.value);
    createBlackHoles();
});

document.getElementById('starCount').addEventListener('change', (e) => {
    starCount = parseInt(e.target.value);
    createStars();
});

document.getElementById('blackHoleStrength').addEventListener('input', (e) => {
    blackHoleStrength = parseInt(e.target.value);
});

document.getElementById('theme').addEventListener('change', (e) => {
    currentTheme = e.target.value;
    document.body.className = currentTheme;
});

document.getElementById('sound').addEventListener('change', (e) => {
    if (e.target.checked) {
        sound.play();
    } else {
        sound.pause();
    }
});

document.getElementById('screenshot').addEventListener('click', () => {
    const dataURL = canvas.toDataURL('image/png');
    const link = document.createElement('a');
    link.href = dataURL;
    link.download = 'black-hole-simulation.png';
    link.click();
});

// Mobile device check
function isMobileDevice() {
    return (typeof window.orientation !== "undefined") || (navigator.userAgent.indexOf('IEMobile') !== -1);
}

if (isMobileDevice()) {
    document.getElementById('mobileWarning').style.display = 'block';
    // Adjust settings for mobile devices
    starCount = 5000; // Reduce star count
    document.getElementById('starCount').value = starCount;
}

// Performance optimization
const offscreenCanvas = new OffscreenCanvas(width, height);
const offscreenCtx = offscreenCanvas.getContext('2d');

function drawOffscreen() {
    offscreenCtx.fillStyle = 'rgba(0, 0, 0, 0.1)';
    offscreenCtx.fillRect(0, 0, width, height);

    for (const blackHole of blackHoles) {
        blackHole.draw(offscreenCtx);
    }

    for (const star of stars) {
        star.update(blackHoles);
        star.draw(offscreenCtx);
    }
}

function render() {
    ctx.drawImage(offscreenCanvas, 0, 0);
}

function optimizedAnimate(currentTime) {
    drawOffscreen();
    render();
    updateInfo(currentTime);
    requestAnimationFrame(optimizedAnimate);
}

// WebGL support check and usage
function initWebGL() {
    const gl = canvas.getContext('webgl2');
    if (!gl) {
        console.log('WebGL not supported, falling back to Canvas API');
        return false;
    }
    // WebGL shader and program setup would go here
    // This is a simplified example of WebGL usage
    console.log('WebGL initialized');
    return true;
}

// Start simulation
function startSimulation() {
    createStars();
    createBlackHoles();
    if (initWebGL()) {
        // WebGL drawing would go here
        requestAnimationFrame(webGLAnimate);
    } else {
        // Canvas API drawing
        requestAnimationFrame(optimizedAnimate);
    }
    if (document.getElementById('sound').checked) {
        sound.play();
    }
}

// Advanced animation effects
function applyBloom(ctx) {
    const imageData = ctx.getImageData(0, 0, width, height);
    const data = imageData.data;
    for (let i = 0; i < data.length; i += 4) {
        data[i] = Math.min(255, data[i] * 1.2);     // Red
        data[i + 1] = Math.min(255, data[i + 1] * 1.2); // Green
        data[i + 2] = Math.min(255, data[i + 2] * 1.2); // Blue
    }
    ctx.putImageData(imageData, 0, 0);
}

// Update function for statistics and info display
function updateInfo(currentTime) {
    fps = 1000 / (currentTime - lastTime);
    lastTime = currentTime;

    document.getElementById('fps').textContent = fps.toFixed(1);
    document.getElementById('activeStars').textContent = stars.length;
    document.getElementById('consumedStars').textContent = consumedStars;
}

// Start the simulation
startSimulation();