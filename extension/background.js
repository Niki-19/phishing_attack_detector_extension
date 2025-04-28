// background.js

// Simulate an AI Model that predicts phishing probability
function fakePhishingAI(url) {
    const phishingKeywords = ["login", "verify", "secure", "account", "update", "bank", "password", "confirm", "signin"];
    let score = 0;

    // Give points for suspicious keywords
    phishingKeywords.forEach(keyword => {
        if (url.toLowerCase().includes(keyword)) {
            score += 15; // Each keyword adds 15% risk
        }
    });

    // Bonus risks
    if (url.length > 75) {
        score += 10; // Long URLs are suspicious
    }
    if (url.startsWith("http://")) {
        score += 10; // Non-HTTPS URLs are suspicious
    }
    if (/\d+\.\d+\.\d+\.\d+/.test(url)) {
        score += 20; // IP address instead of domain
    }

    // Limit the score to 100%
    if (score > 100) {
        score = 100;
    }

    return score;
}

// Listen for messages from content.js
chrome.runtime.onMessage.addListener(function(request, sender, sendResponse) {
    if (request.action === "checkUrl") {
        const url = request.url;

        const phishingScore = fakePhishingAI(url);

        console.log(`[Phishing Detector] URL: ${url} - Score: ${phishingScore}%`);

        // Define threshold: flag as phishing if score > 70%
        const isPhishing = phishingScore >= 70;

        sendResponse({ isPhishing: isPhishing, score: phishingScore });
    }
    return true; // Required for async response
});
