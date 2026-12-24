const START_BUTTON = document.getElementById("BUTTON");
const BACK_BUTTON = document.getElementById("BACK-BUTTON");
const HOME = document.getElementById("HOME");
const TREE = document.getElementById("TREE");



START_BUTTON.addEventListener("click", function() {

    TREE.scrollIntoView({
        behavior: "smooth"
    });
});


BACK_BUTTON.addEventListener("click", function() {

    HOME.scrollIntoView({
        behavior: "smooth"
    });

});


const DECORATIONS = {
    star: "/static/assets/star.png",
    ball: "/static/assets/ornaments.png",
    bell: "/static/assets/bells.png",
    gift: "/static/assets/gifts.png",
    snowflake: "/static/assets/snowflake.png"
};


let SELECTED_DECORATION = "";

const DECORATION_BUTTONS = document.querySelectorAll(".DECORATION-BUTTON");
const TREE_AREA = document.querySelector(".TREE-AREA");
const DECORATION_AREA = document.getElementById("DECORATION-AREA");


DECORATION_BUTTONS.forEach(function(BUTTON) {
    BUTTON.addEventListener("click", function() {
        SELECTED_DECORATION = BUTTON.dataset.decoration;
        alert("Now click on the tree to place your decoration!");
    });
});


//TREE AREA

TREE_AREA.addEventListener("click", function(event) {

    if (SELECTED_DECORATION === "") {
        return;
    }
    const IMAGE = document.createElement("img");
    IMAGE.src = DECORATIONS[SELECTED_DECORATION];
    IMAGE.alt = SELECTED_DECORATION;
    
    const AREA = TREE_AREA.getBoundingClientRect();
    const X = event.clientX - AREA.left;
    const Y = event.clientY - AREA.top;

    IMAGE.classList.add("PLACED-DECORATION");
    IMAGE.style.left = X + "px";
    IMAGE.style.top = Y + "px";

    DECORATION_AREA.appendChild(IMAGE);
});


// SNOW
const SNOW = document.getElementById("SNOW");
for (let i = 0; i < 50; i++) {

    const PARTICLE = document.createElement("div");
    PARTICLE.classList.add("SNOW-PARTICLE");
    const SIZE = Math.random() * 5 + 2;

    PARTICLE.style.width = SIZE + "px";
    PARTICLE.style.height = SIZE + "px";
    PARTICLE.style.left = Math.random() * 100 + "%";
    PARTICLE.style.animationDuration = (Math.random() * 5 + 5) + "s";
    PARTICLE.style.animationDelay = Math.random() * 5 + "s";

    SNOW.appendChild(PARTICLE);
}


const FORM = document.getElementById("MESSAGE-FORM");

FORM.addEventListener("submit", async function(event) {

    event.preventDefault();

    const NAME = document.getElementById("MESSAGE-NAME").value;
    const MESSAGE = document.getElementById("MESSAGE-TEXT").value;
    const STATUS = document.getElementById("MESSAGE-STATUS");

    if (NAME.trim() === "" || MESSAGE.trim() === "") {
        STATUS.textContent = "Please fill both boxes!";
        return;
    }

    const RESPONSE = await fetch("/send-message", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            name: NAME,
            message: MESSAGE
        })
    });

    const RESULT = await RESPONSE.json();

    STATUS.textContent = RESULT.message;

    if (RESPONSE.ok) {
        FORM.reset();
    }

});