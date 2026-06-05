from flask import Flask, request, jsonify, render_template_string
from groq import Groq

app = Flask(__name__)
client = Groq(api_key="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")
MODEL = "llama-3.3-70b-versatile"

HTML = """
<!DOCTYPE html>
<html>
<head><title>Groq Chat</title>
<style>
  body { font-family: sans-serif; max-width: 700px; margin: 40px auto; padding: 0 16px; }
  #box { border: 1px solid #ddd; border-radius: 8px; height: 400px; overflow-y: auto; padding: 16px; margin-bottom: 12px; }
  .user { text-align: right; margin: 8px 0; }
  .bot  { text-align: left;  margin: 8px 0; }
  .bubble { display: inline-block; padding: 8px 12px; border-radius: 12px; max-width: 75%; }
  .user .bubble { background: #185FA5; color: white; }
  .bot  .bubble { background: #f0f0f0; }
  #row  { display: flex; gap: 8px; }
  input { flex: 1; padding: 10px; border: 1px solid #ccc; border-radius: 6px; font-size: 14px; }
  button { padding: 10px 18px; background: #185FA5; color: white; border: none; border-radius: 6px; cursor: pointer; }
</style></head>
<body>
<h2>abg Chatbot</h2>
<div id="box"></div>
<div id="row">
  <input id="inp" placeholder="Type a message…" onkeydown="if(event.key==='Enter') send()" />
  <button onclick="send()">Send</button>
</div>
<script>
  let history = [];
  async function send() {
    const inp = document.getElementById('inp');
    const text = inp.value.trim(); if (!text) return;
    addMsg('user', text); inp.value = '';
    history.push({role:'user', content:text});
    const r = await fetch('/chat', {method:'POST', headers:{'Content-Type':'application/json'},
      body: JSON.stringify({history})});
    const d = await r.json();
    addMsg('bot', d.reply);
    history.push({role:'assistant', content:d.reply});
  }
  function addMsg(role, text) {
    const box = document.getElementById('box');
    box.innerHTML += `<div class="${role}"><span class="bubble">${text}</span></div>`;
    box.scrollTop = box.scrollHeight;
  }
</script>
</body></html>
"""

@app.route("/")
def index(): return render_template_string(HTML)

@app.route("/chat", methods=["POST"])
def chat():
    history = request.json.get("history", [])
    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "system", "content": "You are a helpful assistant."}] + history,
        max_tokens=1024,
    )
    return jsonify({"reply": response.choices[0].message.content})

if __name__ == "__main__":
    app.run(debug=True)