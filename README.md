# AI Research Assistant using LangChain

## 1. Project Overview

The **AI Research Assistant** is a Python-based project that automates the process of researching a given topic using AI.

It uses LangChain and Groq to create AI agents that search for information, read website content, generate research reports, and review the final output.

The main goal of this project is to make online research easier, faster, and more organized.

## 2. Features

- Searches the internet for information on a given topic.
- Extracts useful content from websites.
- Generates a structured research report.
- Reviews the report and provides a score.
- Provides suggestions to improve the report.

## 3. Technologies Used

- **Python** – Main programming language.
- **LangChain** – Used to create AI agents and connect different components.
- **Groq** – Provides the language model.
- **Tavily** – Used for searching the internet.
- **BeautifulSoup** – Extracts text from webpages.
- **Requests** – Fetches webpage content.
- **Python-dotenv** – Manages API keys.

## 4. Project Structure

```text
AI-Research-Assistant/
│
├── agents.py       # Creates AI agents and LLM chains
├── pipeline.py     # Runs the complete research process
├── tools.py        # Contains search and scraping tools
├── .env            # Stores API keys
├── .gitignore      # Ignores unnecessary files
└── README.md       # Project documentation
```

## 5. How the Project Works

The project works in four simple steps:

1. **Search Agent:** Searches the internet using Tavily and collects relevant information.
2. **Reader Agent:** Selects a relevant website and extracts its content.
3. **Writer:** Uses the collected information to generate a detailed research report.
4. **Critic:** Reviews the report, gives a score out of 10, and suggests improvements.

## 6. Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/your-username/AI-Research-Assistant.git
```

### Step 2: Open the Project Folder

```bash
cd AI-Research-Assistant
```

### Step 3: Install Required Libraries

```bash
pip install langchain langchain-groq tavily-python requests beautifulsoup4 python-dotenv
```

### Step 4: Set Up API Keys

Create a `.env` file in the project folder and add:

```env
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
```

You can get API keys from:

- Groq: https://console.groq.com/
- Tavily: https://app.tavily.com/

### Step 5: Run the Project

```bash
python pipeline.py
```

Enter your research topic when asked.

Example:

```text
Enter a research topic: Artificial Intelligence
```

The system will automatically search, read, write, and review the research report.

## 7. Expected Output

The project generates:

- Search results from the internet.
- Extracted website content.
- A research report containing an introduction, key findings, conclusion, and sources.
- Critic feedback with a score, strengths, and areas for improvement.

## 8. Future Enhancements

- Add a simple web interface using Streamlit.
- Generate research reports in PDF format.
- Extract information from multiple websites.
- Add a fact-checking feature.
- Improve the quality of generated reports.

## 9. Conclusion

The AI Research Assistant demonstrates how artificial intelligence and automation can simplify the research process. By combining web search, web scraping, report generation, and AI-based evaluation, the project provides an easy way to collect and organize information on different topics.

---

**Developed using Python, LangChain, Groq, and Tavily.**
