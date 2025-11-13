function typeStory(text) {
    let index = 0;
    let speed = 18;
    let box = document.getElementById("storyBox");
    box.innerHTML = "";

    function type() {
        if (index < text.length) {
            box.innerHTML += text.charAt(index);
            index++;
            setTimeout(type, speed);
        }
    }
    type();
}

function generateStory() {
    const data = {
        title: document.getElementById("title").value,
        region: document.getElementById("region").value,
        tone: document.getElementById("tone").value,
        length: document.getElementById("length").value,
        keywords: document.getElementById("keywords").value
    };

    fetch('/generate', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify(data)
    })
    .then(res => res.json())
    .then(data => {
        typeStory(data.story);
        window.generatedStory = data.story;
    });
}

function readStory() {
    let speech = new SpeechSynthesisUtterance(window.generatedStory);
    speech.rate = 1;
    window.speechSynthesis.speak(speech);
}

function downloadStory() {
    fetch('/download', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({story: window.generatedStory})
    })
    .then(res => res.blob())
    .then(file => {
        let a = document.createElement('a');
        a.href = URL.createObjectURL(file);
        a.download = "story.txt";
        a.click();
    });
}

const recognition = new (window.SpeechRecognition || window.webkitSpeechRecognition)();
function startListening() {
    recognition.start();
    recognition.onresult = (e) => {
        document.getElementById("title").value = e.results[0][0].transcript;
    };
}
