// content.js

function scanLinks() {
    const links = document.querySelectorAll('a');

    links.forEach(link => {
        const url = link.href;

        if (url) {
            chrome.runtime.sendMessage({ action: "checkUrl", url: url }, function(response) {
                if (response && response.isPhishing) {
                    link.style.border = "3px solid red";
                    link.style.backgroundColor = "#ffe6e6";
                    link.title = `⚠️ Suspicious link detected! Phishing Score: ${response.score}%`;
                }
            });
        }
    });
}

window.addEventListener('load', scanLinks);
