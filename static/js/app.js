(() => {
  const cfg = window.ASTRA_CONFIG || {};
  const form = document.getElementById("chat-form");
  if (!form) return;
  const input = document.getElementById("message-input"),
    send = document.getElementById("send-button"),
    messages = document.getElementById("messages"),
    welcome = document.getElementById("welcome"),
    chatArea = document.getElementById("chat-area");
  let sessionId = cfg.sessionId || null;
  function csrf() {
    return (
      document.cookie
        .split("; ")
        .find((x) => x.startsWith("csrftoken="))
        ?.split("=")[1] || cfg.csrfToken
    );
  }
  function addMessage(role, text) {
    const article = document.createElement("article");
    article.className = "message " + role;
    const avatar = document.createElement("div");
    avatar.className = "message-avatar";
    avatar.textContent = role === "user" ? "Y" : "✦";
    const body = document.createElement("div");
    body.className = "message-body";
    const label = document.createElement("div");
    label.className = "message-role";
    label.textContent = role === "user" ? "You" : "Astra";
    const content = document.createElement("div");
    content.className = "message-content";
    content.textContent = text;
    body.append(label, content);
    article.append(avatar, body);
    messages.append(article);
    messages.scrollTop = messages.scrollHeight;
    return content;
  }
  async function newSession() {
    const r = await fetch(cfg.newSessionUrl, {
      method: "POST",
      headers: { "X-CSRFToken": csrf() },
    });
    if (!r.ok) throw new Error("Could not start a conversation");
    const d = await r.json();
    sessionId = d.session_id;
    messages.innerHTML = "";
    welcome.hidden = true;
    chatArea.hidden = false;
    document.getElementById("chat-title").textContent = "New conversation";
    history.replaceState({}, "", "/?session=" + sessionId);
  }
  document.getElementById("new-chat")?.addEventListener("click", async () => {
    try {
      await newSession();
      input.focus();
    } catch (e) {
      alert(e.message);
    }
  });
  document.querySelectorAll("[data-prompt]").forEach((b) =>
    b.addEventListener("click", () => {
      input.value = b.dataset.prompt;
      form.requestSubmit();
    }),
  );
  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    const message = input.value.trim();
    if (!message) return;
    send.disabled = true;
    input.value = "";
    welcome.hidden = true;
    chatArea.hidden = false;
    try {
      if (!sessionId) await newSession();
      addMessage("user", message);
      const output = addMessage("assistant", "Thinking…");
      const r = await fetch(cfg.chatUrl, {
        method: "POST",
        headers: { "Content-Type": "application/json", "X-CSRFToken": csrf() },
        body: JSON.stringify({ message, session_id: sessionId }),
      });
      const data = await r.json();
      if (!r.ok) throw new Error(data.error || "Request failed");
      sessionId = data.session_id;
      output.textContent = data.response;
      history.replaceState({}, "", "/?session=" + sessionId);
    } catch (err) {
      output.textContent = "Error: " + err.message;
    } finally {
      send.disabled = false;
      input.focus();
    }
  });
  input.addEventListener("keydown", (e) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      form.requestSubmit();
    }
  });
})();
