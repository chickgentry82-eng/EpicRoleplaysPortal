// Fade In Animations

const observer = new IntersectionObserver(entries=>{

entries.forEach(entry=>{

if(entry.isIntersecting){

entry.target.classList.add("show");

}

});

});

document.querySelectorAll(".fade-up").forEach(el=>{

observer.observe(el);

});

// Live Clock

function updateClock(){

const now=new Date();

const clock=document.getElementById("clock");

if(clock){

clock.innerHTML=now.toLocaleString();

}

}

setInterval(updateClock,1000);

updateClock();