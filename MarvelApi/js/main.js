appDiv = document.querySelector("#appDiv")
let ts = Date.now();
let pubkey = "aad3f39b8a1712543fcf2a472e7cfb0a";
let pvtkey = "23b055d1e23f822e936c025b43d066b3e1865a14";
let hash = CryptoJS.MD5(ts+pvtkey+pubkey).toString();
let url  = `http://gateway.marvel.com/v1/public/characters?name=Black Cat&ts=${ts}&apikey=${pubkey}&hash=${hash}`;
console.log(url);
fetch(url)
.then(response => response.json())
.then( json => {
    console.log(json)
    json.data.results.map(item => {
        let url = item.thumbnail.path+"."+item.thumbnail.extension
        appDiv.innerHTML += `<div class="item">
        <img src=${url.replace('http', 'https')} />
        <span>${item.name}</span>
        </div>`
    }
    )
})