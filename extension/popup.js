document.addEventListener('DOMContentLoaded', () => {
    const checkButton = document.getElementById('checkButton');
  
    if (checkButton) {
      checkButton.addEventListener('click', () => {
        const url = document.getElementById('urlInput').value;
        console.log("Checking:", url);
  
        fetch('http://127.0.0.1:5000/predict', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ url: url })
        })
        .then(response => response.json())
        .then(data => {
          const resultBox = document.getElementById('result');
          if (data.prediction === 1) {
            resultBox.textContent = "⚠️ This URL is PHISHING!";
            resultBox.style.color = "red";
          } else {
            resultBox.textContent = "✅ This URL is SAFE.";
            resultBox.style.color = "green";
          }
        })
        .catch(error => {
          console.error("Error:", error);
          document.getElementById('result').textContent = "❌ Error: " + error.message;
        });
      });
    } else {
      console.error("🚫 Button with ID 'checkButton' not found in DOM");
    }
  });
  