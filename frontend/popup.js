const chatBox = document.getElementById("chat-box");
const sendBtn = document.getElementById("send");
const promptInput = document.getElementById("prompt");

// Helper: Extract Video ID
function extractVideoId(url) {
  const match = url.match(/[?&]v=([^&]+)/);
  return match ? match[1] : null;
}

// Load history on startup
document.addEventListener("DOMContentLoaded", () => {
  chrome.tabs.query({ active: true, currentWindow: true }, (tabs) => {
    const url = tabs[0].url;
    const videoId = extractVideoId(url);
    if (videoId) {
      loadChatHistory(videoId);
    }
  });
});

function loadChatHistory(videoId) {
  chrome.storage.local.get([videoId], (result) => {
    const history = result[videoId] || [];
    history.forEach((msg) => {
      appendMessage(msg.role, msg.text, false); // false = no animation
    });
  });
}

function saveToHistory(videoId, role, text) {
  chrome.storage.local.get([videoId], (result) => {
    const history = result[videoId] || [];
    history.push({ role, text });
    chrome.storage.local.set({ [videoId]: history });
  });
}

function appendMessage(role, text, animate = true) {
  const msg = document.createElement("div");
  msg.classList.add("message", role);
  chatBox.appendChild(msg);
  chatBox.scrollTop = chatBox.scrollHeight;

  if (role === "bot" && animate) {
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

  chrome.tabs.query({ active: true, currentWindow: true }, (tabs) => {
    const url = tabs[0].url;
    const videoId = extractVideoId(url);

    if (!videoId) {
      appendMessage("bot", "⚠️ Please use this extension on a YouTube video page.", false);
      return;
    }

    // 1. Show and Save User Message
    appendMessage("user", message);
    saveToHistory(videoId, "user", message);
    promptInput.value = "";

    // 2. Show "Thinking..." (don't save yet)
    const thinkingMsg = document.createElement("div");
    thinkingMsg.classList.add("message", "bot");
    thinkingMsg.innerText = "🧠 Thinking...";
    chatBox.appendChild(thinkingMsg);
    chatBox.scrollTop = chatBox.scrollHeight;

    // 3. Send to Background
    chrome.runtime.sendMessage(
      { type: "chat", url: url, prompt: message },
      (response) => {
        // Remove "Thinking..."
        chatBox.removeChild(thinkingMsg);

        const answer = response?.answer || "⚠️ Failed to get response. Check backend.";

        // 4. Show and Save Bot Response
        appendMessage("bot", answer);
        saveToHistory(videoId, "bot", answer);
      }
    );
  });
}

