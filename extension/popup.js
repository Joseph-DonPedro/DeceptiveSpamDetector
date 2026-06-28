document.addEventListener('DOMContentLoaded', async () => {
  const textContainer = document.getElementById('text-container');
  const analyzeBtn = document.getElementById('analyze-btn');
  const statusDisplay = document.getElementById('status-display');
  const resultSection = document.getElementById('result-section');
  
  const trustRing = document.getElementById('trust-ring');
  const trustLabel = document.getElementById('trust-label');
  const trustValue = document.getElementById('trust-value');
  const txtGenuine = document.getElementById('txt-genuine');
  const txtFake = document.getElementById('txt-fake');
  const txtBot = document.getElementById('txt-bot');
  const barGenuine = document.getElementById('bar-genuine');
  const barFake = document.getElementById('bar-fake');
  const barBot = document.getElementById('bar-bot');
  const verdictCard = document.getElementById('verdict-card');
  const verdictLbl = document.getElementById('verdict-lbl');

  let currentTabUrl = "";

  const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
  if (tab && tab.url) {
    currentTabUrl = tab.url;
    textContainer.textContent = `Target Link: ${currentTabUrl}`;
  } else {
    textContainer.textContent = "❌ Unable to detect a valid shopping web link.";
    analyzeBtn.disabled = true;
    analyzeBtn.style.opacity = "0.5";
  }

  function setGaugeValue(percent, color) {
    const radius = 45;
    const circumference = 2 * Math.PI * radius;
    const offset = circumference - (percent / 100) * circumference;
    trustRing.style.strokeDasharray = `${circumference}`;
    trustRing.style.strokeDashoffset = offset;
    trustRing.style.stroke = color;
  }

  analyzeBtn.addEventListener('click', async () => {
    if (!currentTabUrl) return;

    analyzeBtn.style.display = 'none';
    textContainer.style.display = 'none';
    statusDisplay.textContent = "🕸️ Deploying ScrapeGraphAI... (Processing Web Elements)";
    resultSection.style.display = "none";

    try {
      const response = await fetch('http://127.0.0.1:8000/analyze', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ url: currentTabUrl })
      });

      if (!response.ok) {
        throw new Error(`Server returned code: ${response.status}`);
      }

      const data = await response.json();
      statusDisplay.textContent = "";

      if (data.status === "success") {
        const truthful = data.metrics.truthful_pct;
        const deceptive = data.metrics.deceptive_pct;
        const ai = data.metrics.ai_pct;

        txtGenuine.textContent = `${truthful}%`;
        txtFake.textContent = `${deceptive}%`;
        txtBot.textContent = `${ai}%`;

        barGenuine.style.width = `${truthful}%`;
        barFake.style.width = `${deceptive}%`;
        barBot.style.width = `${ai}%`;

        const trustScore = truthful;
        trustValue.textContent = `${Math.round(trustScore)}%`;

        let stateLabel = data.verdict;
        let stateColor = data.badge_color;
        let stripBg = `rgba(${stateColor === "#22c55e" ? "34,197,94" : stateColor === "#f97316" ? "249,115,22" : "239,68,68"}, 0.08)`;

        trustLabel.textContent = stateLabel;
        trustLabel.style.color = stateColor;
        setGaugeValue(trustScore, stateColor);

        verdictLbl.textContent = stateLabel;
        verdictLbl.style.color = stateColor;
        verdictCard.style.borderLeftColor = stateColor;
        verdictCard.style.backgroundColor = stripBg;

        resultSection.style.display = "block";
        statusDisplay.style.display = "none";
      } else {
        statusDisplay.textContent = "❌ Analysis structural data processing anomaly.";
        analyzeBtn.style.display = 'block';
        textContainer.style.display = 'block';
      }
    } catch (err) {
      console.error(err);
      statusDisplay.textContent = "❌ Connection Refused. Verify main.py is running.";
      analyzeBtn.style.display = 'block';
      textContainer.style.display = 'block';
    }
  });
});