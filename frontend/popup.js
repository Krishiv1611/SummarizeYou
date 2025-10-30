const chatBox = document.getElementById("chat-box");
const sendBtn = document.getElementById("send");
const promptInput = document.getElementById("prompt");

function appendMessage(role, text) {
  const msg = document.createElement("div");
  msg.classList.add("message", role);
  chatBox.appendChild(msg);
  chatBox.scrollTop = chatBox.scrollHeight;

  if (role === "bot") {
    typeText(msg, text);
  } else {
    msg.innerText = text;
  }
}

function typeText(element, text, speed = 20) {
  let i = 0;
  const typingInterval = setInterval(() => {
    element.textContent += text.charAt(i);
    i++;
    chatBox.scrollTop = chatBox.scrollHeight;
    if (i >= text.length) clearInterval(typingInterval);
  }, speed);
}

sendBtn.addEventListener("click", () => sendMessage());
promptInput.addEventListener("keypress", (e) => {
  if (e.key === "Enter" && !e.shiftKey) {
    e.preventDefault();
    sendMessage();
  }
});

function sendMessage() {
  const message = promptInput.value.trim();
  if (!message) return;

  appendMessage("user", message);
  promptInput.value = "";

  appendMessage("bot", "🧠 Thinking...");

  chrome.tabs.query({ active: true, currentWindow: true }, (tabs) => {
    const url = tabs[0].url;
    chrome.runtime.sendMessage(
      { type: "chat", url: url, prompt: message },
      (response) => {
        const messages = document.getElementsByClassName("bot");
        const lastBot = messages[messages.length - 1];
        lastBot.innerText =
          response?.answer || "⚠️ Failed to get response. Check backend.";
      }
    );
  });
}

