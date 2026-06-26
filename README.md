# 🎥 Agentic YouTube Analyzer

> 🚀 An Agentic AI-powered YouTube Video Analyzer built with **Streamlit**, **Agno Agents**, and **OpenAI/Groq** that transforms any YouTube video into detailed summaries, timelines, key insights, and actionable takeaways.

---

## ✨ Features

- 🎥 Analyze any public YouTube video using its URL
- 🤖 Powered by Agentic AI
- 📝 Generate detailed AI-powered summaries
- ⏱️ Create structured timelines
- 📚 Extract important concepts
- 🎯 Highlight key takeaways
- 💡 Generate actionable insights
- 📺 Fetch video metadata automatically
- 📄 Retrieve transcripts (when available)
- ⚡ Clean and interactive Streamlit interface

---

## 🛠️ Tech Stack

- 🐍 Python
- 🎈 Streamlit
- 🤖 Agno Agents
- 🧠 OpenAI / Groq
- 📺 YouTube Tools
- 🔐 Python Dotenv

---

## 📂 Project Structure

```bash
agentic-youtube-analyzer/
│
├── ui.py
├── youtube_analyzer.py
├── .env
├── requirements.txt
└── README.md
```

---

## 🚀 Installation

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/agentic-youtube-analyzer.git

cd agentic-youtube-analyzer
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

**Windows**

```bash
.venv\Scripts\activate
```

**Mac/Linux**

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file.

For OpenAI:

```env
OPENAI_API_KEY=your_api_key
```

or for Groq:

```env
GROQ_API_KEY=your_api_key
```

### 6. Run the application

```bash
streamlit run ui.py
```

---

## 🎥 How It Works

```
YouTube URL
      │
      ▼
YouTube Tools
(Video Metadata + Transcript)
      │
      ▼
Agentic AI Agent
      │
      ▼
LLM Analysis
      │
      ▼
📄 Summary
⏱️ Timeline
🎯 Key Takeaways
📚 Important Concepts
⭐ Final Conclusion
```

---

## 📸 Demo

> Add screenshots or a GIF here.

Example:

```
assets/demo.gif
```

---

## 📌 Example Output

✅ Video Overview

✅ Complete Summary

✅ Timeline

✅ Key Takeaways

✅ Important Concepts

✅ Actionable Insights

✅ Final Conclusion

---

## 🚀 Future Enhancements

- 🌍 Multi-language support
- 💬 Chat with YouTube videos
- 📥 Export analysis as PDF
- 📄 Export analysis as Markdown
- 💾 Save previous analyses
- 📊 Video sentiment analysis
- 🔍 Keyword extraction
- 🎧 Podcast summarization
- 📈 Analytics Dashboard

---

## 🎯 Use Cases

- 📚 Students learning from educational videos
- 👨‍💻 Developers watching technical tutorials
- 🎓 Educators preparing notes
- 📈 Researchers analyzing content
- 💼 Professionals extracting webinar insights
- 🎥 Content creators studying competitors

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository
2. Create your feature branch

```bash
git checkout -b feature-name
```

3. Commit your changes

```bash
git commit -m "Add awesome feature"
```

4. Push to your branch

```bash
git push origin feature-name
```

5. Open a Pull Request

---

## ⭐ Show Your Support

If you found this project useful,

⭐ Star this repository

🍴 Fork it

💖 Share it with others

---

## 📬 Connect With Me

**GitHub:** https://github.com/Riyanshu-07

**LinkedIn:** https://www.linkedin.com/in/riyanshu-kandwal-555433309

---

## 📄 License

This project is licensed under the **MIT License**.

---

<div align="center">

### ⭐ Don't forget to Star this repository if you found it useful! ⭐

Made with ❤️ using **Python**, **Streamlit**, **Agentic AI**, and **LLMs**.

</div>
