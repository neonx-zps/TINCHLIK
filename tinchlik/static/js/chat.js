const input = document.getElementById("msgInput");
const box = document.getElementById("messages");

// ENTER bosilganda yuborish
input.addEventListener("keydown", function (event) {
    if (event.key === "Enter") {
        sendMsg();
    }
});

function sendMsg() {

    let text = input.value;

    if (!text.trim()) {
        return;
    }

    fetch("/send-message/", {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
            "X-CSRFToken": getCookie("csrftoken")
        },
        body: JSON.stringify({
            message: text
        })
    })
        .then(res => res.json())
        .then(data => {

            if (data.status === "ok") {

                let div = document.createElement("div");
                div.classList.add("msg", "right");
                div.innerText = text;

                box.appendChild(div);

                input.value = "";

            }
        });

}

// CSRF FIX
function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== "") {
        const cookies = document.cookie.split(";");
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            if (cookie.substring(0, name.length + 1) === (name + "=")) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}

function addMessage(text, type) {
    const box = document.getElementById("messages");

    let div = document.createElement("div");
    div.classList.add("msg", type);
    div.innerText = text;

    box.appendChild(div);

    // avtomatik pastga scroll
    box.scrollTop = box.scrollHeight;
}

function loadMessages() {
    fetch("/get-messages/")
        .then(res => res.json())
        .then(data => {

            const box = document.getElementById("messages");
            box.innerHTML = "";

            data.forEach(m => {
                let div = document.createElement("div");
                div.classList.add("msg", "left");
                div.innerHTML = `<b>${m.user}</b>: ${m.text} <small>${m.time}</small>`;
                box.appendChild(div);
            });

            box.scrollTop = box.scrollHeight;
        });
}

loadMessages();
setInterval(loadMessages, 3000); // realtime feel

function addMessage(text, side) {

    const div = document.createElement("div");
    div.classList.add("msg", side);

    // message ID (fake yoki backenddan keladi)
    div.setAttribute("data-id", Date.now());

    // TEXT
    const msgText = document.createElement("div");
    msgText.classList.add("msg-text");
    msgText.innerText = text;

    // 3 DOT BUTTON
    const btn = document.createElement("div");
    btn.classList.add("msg-menu-btn");
    btn.innerHTML = "⋮";
    btn.onclick = function () {
        toggleMenu(this);
    };

    // MENU
    const menu = document.createElement("div");
    menu.classList.add("msg-menu");

    menu.innerHTML = `
        <div onclick="copyMsg(this)">📋 Copy</div>
        <div onclick="deleteMsg(this)">🗑 Delete</div>
    `;

    // append hammasi
    div.appendChild(msgText);
    div.appendChild(btn);
    div.appendChild(menu);

    messages.appendChild(div);

    messages.scrollTop = messages.scrollHeight;
}

function toggleMenu(el) {
    let menu = el.nextElementSibling;

    menu.style.display = menu.style.display === "block"
        ? "none"
        : "block";
}

function copyMsg(el) {
    let msg = el.closest(".msg").querySelector(".msg-text").innerText;

    navigator.clipboard.writeText(msg);

    alert("Copied ✅");

    el.parentElement.style.display = "none";
}

function deleteMsg(el) {
    let msgBox = el.closest(".msg");
    msgBox.remove();
}
addMessage(text, "right");