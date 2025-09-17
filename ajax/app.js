const app = document.querySelector("#app");

const Avatar = props => {
    const src = `https://randomuser.me/api/portraits/${props.gender}/${props.id}.jpg`;
    return `<picture>
                <img src="${src}" />
                <b>${props.name}</b>
            </picture>`;
}

app.innerHTML += Avatar({id: 10, name: "Natalia", gender: "women"});
app.innerHTML += Avatar({id: 12, name: "Maria", gender: "women"});
app.innerHTML += Avatar({id: 14, name: "Alicia", gender: "women"});

app.querySelectorAll("img").forEach(img => {
    img.addEventListener('click', () => {
        img.classList.toggle('disabled');
    })
});

const masc = document.querySelector("#M");
masc.addEventListener('click', () => {
    app.innerHTML = "";
    fetch('https://randomuser.me/api/?gender=male&results=25')
        .then((response) => response.json())
        .then( (json) => json.results.forEach( (element) => {
            srcArr = element.picture.large.split("/");
            userId = srcArr[srcArr.length -1].slice(0, srcArr[srcArr.length-1].length -4)
            app.innerHTML+= Avatar({id: userId, name: element.name.first, gender: "men"})
        }))
})

const fem = document.querySelector("#F");
fem.addEventListener('click', () => {
    app.innerHTML = "";
    fetch('https://randomuser.me/api/?gender=female&results=25')
    .then((response) => response.json())
    .then( (json) => json.results.forEach( (element) => {
        srcArr = element.picture.large.split("/");
        userId = srcArr[srcArr.length -1].slice(0, srcArr[srcArr.length-1].length -4)
        app.innerHTML+= Avatar({id: userId, name: element.name.first, gender: "women"})
    }))
})