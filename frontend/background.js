chrome.runtime.onMessage.addListener((message, sender, sendResponse) => {
  if (message.type === "chat") {
    fetch("http://127.0.0.1:8000/api/chat/", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        url: message.url,
        message: message.prompt
      }),
    })
      .then((res) => res.json())
      .then((data) => sendResponse(data))
      .catch((err) => sendResponse({ status: "error", detail: err.toString() }));
    return true; // async response
  }
});
