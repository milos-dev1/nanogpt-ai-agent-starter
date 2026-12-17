const runButton = document.querySelector("#run");
runButton.addEventListener("click", async () => {
  const task = document.querySelector("#task").value.trim();
  const status = document.querySelector("#status");
  const result = document.querySelector("#result");
  if (task.length < 2) { status.textContent = "Please enter a task."; return; }
  runButton.disabled = true;
  status.textContent = "Agent is working...";
  result.classList.add("hidden");
  try {
    const response = await fetch("/api/agent", {
      method: "POST", headers: {"Content-Type": "application/json"},
      body: JSON.stringify({task})
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.detail || "The request failed.");
    document.querySelector("#answer").textContent = data.answer;
    const list = document.querySelector("#actions");
    list.replaceChildren();
    for (const action of data.actions) {
      const item = document.createElement("li");
      item.className = "action";
      const title = document.createElement("strong");
      title.textContent = "Step " + action.step + ": " + action.tool;
      const detail = document.createElement("p");
      detail.textContent = "Arguments: " + JSON.stringify(action.arguments) + "\nResult: " + action.observation;
      item.append(title, detail);
      list.append(item);
    }
    result.classList.remove("hidden");
    status.textContent = "Finished in " + data.steps + " model step(s).";
  } catch (error) {
    status.textContent = error.message;
  } finally {
    runButton.disabled = false;
  }
});
