console.log("App Loaded");

function fetchUsers() {
    fetch("/search?q=a")
    .then(res => res.text())
    .then(data => console.log(data));
}

function showMessage() {
    let input = document.getElementById("msg").value;
    document.getElementById("output").innerHTML = input;
}

function updateBio() {
    let bio = document.getElementById("bio").value;

    fetch("/update", {
        method: "POST",
        headers: {"Content-Type": "application/x-www-form-urlencoded"},
        body: "username=admin&bio=" + bio
    })
    .then(res => res.text())
    .then(data => console.log(data));
}

for(let i=0;i<120;i++){
    console.log("JS line", i);
}

function a(){return 1;}
function b(){return 2;}
function c(){return 3;}
function d(){return 4;}
function e(){return 5;}
