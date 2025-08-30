chrome.runtime.onInstalled.addListener(() => {
  chrome.contextMenus.create({
    id: "checkPhishing",
    title: "Check for Phishing",
    contexts: ["link"]
  });
});

chrome.contextMenus.onClicked.addListener((info) => {
  if (info.menuItemId === "checkPhishing" && info.linkUrl) {
    checkUrl(info.linkUrl);
  }
});

async function checkUrl(url) {
  try {
    const response = await fetch('http://localhost:5000/predict', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ url })
    });
    const data = await response.json();
    
    if (data.prediction === 0) {
      chrome.notifications.create({
        type: 'basic',
        iconUrl: 'icons/icon48.png',
        title: 'Phishing Alert',
        message: 'This link appears dangerous: ' + url
      });
    }
  } catch (error) {
    console.error("Error:", error);
  }
}