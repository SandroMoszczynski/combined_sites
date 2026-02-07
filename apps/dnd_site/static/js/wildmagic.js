document.getElementById("rolld6").addEventListener("click", rollD6)
document.getElementById("rolld10").addEventListener("click", rollD10)
document.getElementById("rolld10_right").addEventListener("click", rollD10Right)
document.getElementById("rolld100").addEventListener("click", rollD100)

const startResult = document.getElementById("start_roll_result")
const selectionInput = document.getElementById("selection_input")
const selectionRoll = document.getElementById("selection_roll")
const endResult = document.getElementById("selection_roll_result")
const resultD100 = document.getElementById("roll_result_d100")
const resultD10right = document.getElementById("selection_roll_result_right")

async function rollD6(event) {
    selectionInput.setAttribute("hidden", "")
    selectionRoll.setAttribute("hidden", "")
    endResult.setAttribute("hidden", "")
    value =  startResult.querySelector("#value")
    effect = startResult.querySelector("#effect")
    url = startResult.querySelector("a")

    value.setAttribute("hidden", "")
    effect.setAttribute("hidden", "")
    url.setAttribute("hidden", "")
    
    roll = Math.floor(Math.random()*6) + 1
    if (roll == 1){
        wmt = Math.floor(Math.random()*100) + 1
        dataDict = await getWildMagicValue(wmt)
        effect.innerText  = dataDict.effect
        effect.removeAttribute("hidden");
        if (dataDict.url){
            url.href = dataDict.url
            url.removeAttribute("hidden");
        }
        else {
            url.setAttribute("hidden", "")
        }
    }
    value.innerText = "Got roll: " + roll
    value.removeAttribute("hidden");
    startResult.removeAttribute("hidden");
    if (roll==6){
        selectionInput.removeAttribute("hidden");
        selectionRoll.removeAttribute("hidden");
    }
}

async function rollD10(event) {
    min = parseInt(document.getElementById("d10_input").value)
    max = min + 9;
    result = Math.floor(Math.random() * (max - min + 1) + min); 
    dataDict = await getWildMagicValue(result)

    endResult.removeAttribute("hidden");
    value =  endResult.querySelector("#value")
    effect = endResult.querySelector("#effect")
    url = endResult.querySelector("a")

    url.setAttribute("hidden", "")
    effect.removeAttribute("hidden");
    value.removeAttribute("hidden");
    effect.innerText = dataDict.effect
    value.innerText = "Got roll: " + result
    if (dataDict.url){
        url.href = dataDict.url
        url.removeAttribute("hidden");
    }
    else {
        url.setAttribute("hidden", "")
    }
}

async function rollD100(event) {
    roll = Math.floor(Math.random()*100) + 1
    dataDict = await getWildMagicValue(roll)

    resultD100.removeAttribute("hidden");
    value =  resultD100.querySelector("#value")
    effect = resultD100.querySelector("#effect")
    url = resultD100.querySelector("a")

    url.setAttribute("hidden", "")
    effect.removeAttribute("hidden");
    value.removeAttribute("hidden");
    effect.innerText = dataDict.effect
    value.innerText = "Got roll: " + roll
    if (dataDict.url){
        url.href = dataDict.url
        url.removeAttribute("hidden");
    }
    else {
        url.setAttribute("hidden", "")
    }
}

async function rollD10Right(event) {
    min = parseInt(document.getElementById("d10_input_right").value)
    max = min + 9;
    result = Math.floor(Math.random() * (max - min + 1) + min); 
    dataDict = await getWildMagicValue(result)
    
    resultD10right.removeAttribute("hidden");
    value =  resultD10right.querySelector("#value")
    effect = resultD10right.querySelector("#effect")
    url = resultD10right.querySelector("a")

    url.setAttribute("hidden", "")
    effect.removeAttribute("hidden");
    value.removeAttribute("hidden");
    effect.innerText = dataDict.effect
    value.innerText = "Got roll: " + result
    if (dataDict.url){
        url.href = dataDict.url
        url.removeAttribute("hidden");
    }
    else {
        url.setAttribute("hidden", "")
    }
}

async function getWildMagicValue(value) {
    let response = await fetch("/api/getwildmagicvalue/" + value + "/", {
        method: "GET",
        mode: "cors", 
        credentials: "same-origin",
        headers: {
          'X-CSRFToken': csrfToken,
        },
        referrerPolicy: "no-referrer", 
      });
      return(response.json());
}