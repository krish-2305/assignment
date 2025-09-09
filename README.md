# AI Use Case Generator  

The **AI Use Case Generator** is a Streamlit-based web application that generates **AI/ML use case reports** for any given company. It leverages **CrewAI agents**, **LangChain with Google Gemini**, and the **Tavily Search API** to analyze industries, generate tailored AI/ML use cases, and compile structured reports with relevant datasets. Users can view results in the UI and download them as a formatted **PDF**.  

---

## 🚀 Features  

- 🔎 **Research Company**: Analyzes a company’s industry, offerings, and competitors via Tavily Search.  
- 🤖 **AI/ML Use Cases**: Generates **3 AI/ML use cases** tailored to the company, including objectives, applications, and benefits.  
- 📊 **Structured Report**: Provides an **industry overview, detailed use cases, and dataset references**.  
- 📄 **PDF Export**: Downloadable PDF reports with **formatted text and clickable dataset links**.  
- 🎨 **Custom UI Styling**: Responsive Streamlit interface with **custom CSS** for a polished look.  

---

## ⚙️ Prerequisites  

- **Python**: 3.8+  
- **API Keys**:  
  - `GOOGLE_API_KEY` → Google Gemini LLM  
  - `TAVILY_API_KEY` → Tavily Search API  


---

## 🔑 Setup & Installation  

1. **Clone the repository**  
```bash
git clone https://github.com/yourusername/ai-use-case-generator.git
cd ai-use-case-generator
