<h1 align="center">🧠 Q&A Chatbot with OpenAI & Groq (LangChain + Streamlit)</h1>

<p align="center">
A fully interactive <b>AI-powered Q&A chatbot</b> built using <b>LangChain</b> and <b>Streamlit</b>, supporting both <b>OpenAI</b> and <b>Groq</b> models.<br>
This chatbot provides real-time responses with a <b>typing animation</b>, giving it a ChatGPT-like experience.
</p>

---

<h2>🚀 Features</h2>

<ul>
<li>✅ Choose between <b>OpenAI</b> and <b>Groq (free)</b> model providers</li>
<li>✅ Supports models like <b>GPT-4, GPT-4-Turbo, LLaMA-3, Mixtral</b>, and more</li>
<li>✅ Dynamic <b>temperature</b> and <b>max token</b> control</li>
<li>✅ Smooth <b>typing animation</b> for generated responses</li>
<li>✅ Built with <b>LangChain</b>, <b>Streamlit</b>, and <b>Python 3.10+</b></li>
<li>✅ Secure API key management using <b>.env</b> file</li>
<li>✅ Clean, modular, and extendable architecture</li>
</ul>

---

<h2>🧰 Tech Stack</h2>

<ul>
<li>🐍 Python 3.10+</li>
<li>💡 Streamlit — for interactive UI</li>
<li>🔗 LangChain — for LLM chaining & prompt handling</li>
<li>🤖 OpenAI / Groq — for LLM APIs</li>
<li>🧾 python-dotenv — for environment variable management</li>
</ul>

---

<h2>📂 Project Structure</h2>

<pre>
Q&A Chatbot/
│
├── app.py               # Main Streamlit application
├── requirements.txt     # Python dependencies
├── .env.example         # Example of environment variables
└── README.md            # Project documentation
</pre>

---

<h2>⚙️ Setup Instructions</h2>

<h3>1️⃣ Clone the Repository</h3>

<pre><code>git clone https://github.com/&lt;your-username&gt;/QnA-Chatbot.git
cd QnA-Chatbot
</code></pre>

<h3>2️⃣ Create and Activate a Virtual Environment</h3>

<p><b>Using Conda:</b></p>

<pre><code>conda create -p llm_env python=3.10 -y
conda activate ./llm_env
</code></pre>

<p><b>Using Virtualenv:</b></p>

<pre><code>python -m venv llm_env
llm_env\Scripts\activate    # on Windows
source llm_env/bin/activate # on macOS/Linux
</code></pre>

<h3>3️⃣ Install Dependencies</h3>

<pre><code>pip install -r requirements.txt
</code></pre>

<h3>4️⃣ Configure the .env File</h3>

<p>Create a <code>.env</code> file in your project root and add your API keys:</p>

<pre><code># .env file
# Optional LangSmith (for tracing/debugging)
LANGCHAIN_API_KEY=

# OpenAI API Key (for GPT models)
OPENAI_API_KEY=sk-xxxxxx

# Groq API Key (for free LLMs)
GROQ_API_KEY=gsk-xxxxxx
</code></pre>

<p>💡 <b>Tip:</b> Get a free Groq API key from 
<a href="https://console.groq.com/keys" target="_blank">https://console.groq.com/keys</a>
</p>

<h3>5️⃣ Run the Chatbot</h3>

<pre><code>streamlit run app.py
</code></pre>

<p>App will run at: 
<a href="http://localhost:8501" target="_blank">http://localhost:8501</a>
</p>

---

<h2>💬 How to Use</h2>

<ol>
<li>Launch the app with <code>streamlit run app.py</code></li>
<li>Select a <b>Model Provider</b>:
    <ul>
        <li>OpenAI → GPT-4 / GPT-4-Turbo / GPT-4o (requires OpenAI API key)</li>
        <li>Groq → LLaMA-3, Mixtral, Gemma (free and fast)</li>
    </ul>
</li>
<li>Enter your API key in the sidebar</li>
<li>Adjust <b>Temperature</b> (creativity) and <b>Max Tokens</b> (response length)</li>
<li>Ask your question and enjoy real-time typing responses 🧠</li>
</ol>

---

<h2>🪄 Example Demo</h2>

<pre><code><b>User:</b> What is LangChain used for?

<b>Chatbot:</b> LangChain is a powerful open-source framework that helps developers build applications powered by large language models (LLMs),
such as chatbots, retrieval-augmented generation systems, and autonomous agents.
</code></pre>

---

<h2>📸 App Preview</h2>

<p align="center">
  <img src="Dashboard_Preview.png" alt="App Preview" width="800" style="border-radius:10px; box-shadow:0 0 10px rgba(0,0,0,0.2);">
</p>

<p align="center">
<b>💬 A modern Streamlit-based Q&A chatbot UI with real-time typing animation</b>
</p>

---

<h2>📦 Example requirements.txt</h2>

<pre><code>streamlit
openai
langchain
langchain-openai
langchain-groq
python-dotenv
</code></pre>

---

<h2>⚡ Troubleshooting</h2>

<table>
<tr><th>Issue</th><th>Cause</th><th>Fix</th></tr>
<tr><td>TypeError: str expected, not NoneType</td><td>Missing .env key</td><td>Add API keys or wrap in if-check</td></tr>
<tr><td>Duplicate selectbox error</td><td>Multiple widgets with same label</td><td>Assign unique <code>key</code> argument</td></tr>
<tr><td>ModuleNotFoundError</td><td>Dependencies not installed</td><td><code>pip install -r requirements.txt</code></td></tr>
<tr><td>No response</td><td>Invalid API key</td><td>Verify or switch provider</td></tr>
</table>

---

<h2>🧠 Future Enhancements</h2>

<ul>
<li>💾 Add chat history persistence</li>
<li>🔊 Add voice input/output</li>
<li>🤖 Integrate Ollama (local models)</li>
<li>📊 Store conversations in LangSmith or database</li>
</ul>

---

<h2>🧑‍💻 Author</h2>

<p>
<b>Arvinth Athikesav</b><br>
📧 arvinthathikesav@gmail.com<br>
</p>

---

<h2>🪪 License</h2>

<p>
This project is licensed under the <b>MIT License</b>.<br>
You are free to use, modify, and distribute this project with attribution.
</p>
