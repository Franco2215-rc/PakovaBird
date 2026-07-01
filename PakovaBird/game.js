const canvas = document.getElementById("gameCanvas");
const ctx = canvas.getContext("2d");

const menu = document.getElementById("menu");
const playBtn = document.getElementById("playBtn");

const scoreText = document.getElementById("score");
const recordText = document.getElementById("record");

const fondo = new Image();
fondo.src = "assets/fondo.png";

const patoImg = new Image();
patoImg.src = "assets/PakovaDuck.png";

const monedaImg = new Image();
monedaImg.src = "assets/bananaMoneda.png";

const saltoSound = new Audio("assets/SonidoSalto.mp3");
const monedaSound = new Audio("assets/moneda.mp3");
const gameOverSound = new Audio("assets/Gameover.mp3");
const musica = new Audio("assets/Musicadefondo.mp3");

musica.loop = true;

let bird;
let pipes;
let coins;
let score;
let speed;
let gameOver;
let frame;

let record = localStorage.getItem("pakovaRecord") || 0;

recordText.textContent = "Record: " + record;

function resetGame(){

    bird = {
        x:120,
        y:350,
        width:80,
        height:80,
        velocity:0
    };

    pipes = [];
    coins = [];

    score = 0;
    speed = 4;
    frame = 0;
    gameOver = false;

    scoreText.textContent = "Puntos: 0";
}

function createPipe(){

    let gap = 260;

    let topHeight =
        Math.random()*250 + 100;

    pipes.push({
        x:500,
        top:topHeight,
        bottom:topHeight + gap,
        counted:false
    });

    coins.push({
        x:540,
        y:topHeight + gap/2 - 20,
        collected:false
    });
}

function jump(){

    if(gameOver) return;

    bird.velocity = -10;

    saltoSound.currentTime = 0;
    saltoSound.play();
}

function collision(a,b){

    return (
        a.x < b.x + b.width &&
        a.x + a.width > b.x &&
        a.y < b.y + b.height &&
        a.y + a.height > b.y
    );
}

function endGame(){

    gameOver = true;

    gameOverSound.play();

    if(score > record){

        record = score;

        localStorage.setItem(
            "pakovaRecord",
            record
        );

        recordText.textContent =
            "Record: " + record;
    }

    menu.style.display = "block";
    playBtn.textContent = "Reiniciar";
}

function update(){

    if(gameOver) return;

    frame++;

    bird.velocity += 0.6;
    bird.y += bird.velocity;

    if(frame % 100 === 0){
        createPipe();
    }

    for(let i=pipes.length-1;i>=0;i--){

        let p = pipes[i];

        p.x -= speed;

        if(!p.counted && p.x < bird.x){

            p.counted = true;

            score++;

            scoreText.textContent =
                "Puntos: " + score;

            monedaSound.play();

            speed =
                Math.min(10,
                4 + Math.floor(score/10));
        }

        let topRect = {
            x:p.x,
            y:0,
            width:80,
            height:p.top
        };

        let bottomRect = {
            x:p.x,
            y:p.bottom,
            width:80,
            height:700
        };

        if(
            collision(bird,topRect) ||
            collision(bird,bottomRect)
        ){
            endGame();
        }

        if(p.x < -100){
            pipes.splice(i,1);
        }
    }

    for(let c of coins){

        if(c.collected) continue;

        let coinRect = {
            x:c.x,
            y:c.y,
            width:40,
            height:40
        };

        if(collision(bird,coinRect)){

            c.collected = true;

            score += 5;

            monedaSound.play();

            scoreText.textContent =
                "Puntos: " + score;
        }

        c.x -= speed;
    }

    if(
        bird.y < 0 ||
        bird.y + bird.height > 700
    ){
        endGame();
    }
}

function draw(){

    ctx.clearRect(0,0,500,700);

    ctx.drawImage(
        fondo,
        0,
        0,
        500,
        700
    );

    for(let p of pipes){

        ctx.fillStyle = "green";

        ctx.fillRect(
            p.x,
            0,
            80,
            p.top
        );

        ctx.fillRect(
            p.x,
            p.bottom,
            80,
            700
        );
    }

    for(let c of coins){

        if(!c.collected){

            ctx.drawImage(
                monedaImg,
                c.x,
                c.y,
                40,
                40
            );
        }
    }

    ctx.drawImage(
        patoImg,
        bird.x,
        bird.y,
        bird.width,
        bird.height
    );
}

function loop(){

    update();
    draw();

    requestAnimationFrame(loop);
}

playBtn.addEventListener("click",()=>{

    menu.style.display="none";

    musica.currentTime = 0;
    musica.play();

    resetGame();
});

document.addEventListener(
    "keydown",
    e=>{
        if(e.code==="Space"){
            jump();
        }
    }
);

canvas.addEventListener(
    "click",
    jump
);
const recordBtn =
document.getElementById("recordBtn");

const helpBtn =
document.getElementById("helpBtn");

const exitBtn =
document.getElementById("exitBtn");

recordBtn.addEventListener(
    "click",
    ()=>{
        alert(
            "🏆 Récord actual: " +
            record
        );
    }
);

helpBtn.addEventListener(
    "click",
    ()=>{
        alert(
`📖 Cómo jugar

ESPACIO o CLICK para saltar.

🍌 Las bananas dan +5 puntos.

🏆 Intenta superar tu récord.

Evita los tubos.`
        );
    }
);

exitBtn.addEventListener(
    "click",
    ()=>{
        window.close();
    }
);

resetGame();
loop();