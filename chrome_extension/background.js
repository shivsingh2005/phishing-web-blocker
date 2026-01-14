chrome.webNavigation.onCompleted.addListener(async (details) => {
  if (details.frameId !== 0) return;

  const url = details.url;

  // Ignore chrome pages
  if (url.startsWith("chrome://") || url.startsWith("chrome-extension://"))
    return;

  try {
    const response = await fetch("http://127.0.0.1:8000/predict", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ url })
    });

    const data = await response.json();

    if (data.prediction === "Phishing") {
      chrome.tabs.update(details.tabId, {
        url: chrome.runtime.getURL("blocked.html")
      });
    }
  } catch (e) {
    console.error("API error:", e);
  }
});
