let chatHistory = [];

function saveToHistory(q, a, s) {
  chatHistory.push({ q, a, s });
  renderHistory();
}

function renderHistory() {
  const list = document.getElementById("historyList");
  list.innerHTML = "";

  chatHistory.forEach((item, i) => {
    const div = document.createElement("div");
    div.className = "history-item";
    div.innerText = item.q;
    div.onclick = () => {
      document.getElementById("messages").innerHTML = "";
      addMessage(item.q, "user");
      addMessage(item.a, "bot", item.s);
    };
    list.appendChild(div);
  });
}
