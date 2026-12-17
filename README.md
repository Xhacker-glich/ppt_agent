# 🤖 PPT Agent – AI-Powered PowerPoint Generator

An AI-powered PowerPoint generation application that automatically creates professional presentations from a simple text prompt.

PPT Agent uses **Generative AI and Large Language Models (LLMs)** to generate structured presentation content and converts it into downloadable PowerPoint slides using Python.

Simply enter a topic, select the number of slides, and let AI generate your presentation.

## ✨ Key Features

- **AI-Powered Content Generation:** Generate presentation content from natural language prompts.
- **Automated Slide Creation:** Automatically creates multiple slides with titles and bullet points.
- **Custom Slide Count:** Choose between 3 and 15 slides.
- **Structured Content:** Generates introductions, key points, and conclusions.
- **PowerPoint Export:** Download presentations in editable `.pptx` format.
- **FastAPI Backend:** Provides an API for presentation generation.
- **Web Interface:** Generate presentations through a simple frontend.
- **Input Validation:** Validates presentation topics and slide counts.
- **Error Handling:** Handles invalid AI responses and generation failures.

## 🛠️ Tech Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| LLM | Groq – GPT-OSS 120B |
| AI Framework | LangChain |
| Backend | FastAPI |
| Data Validation | Pydantic |
| PowerPoint Generation | python-pptx |
| Frontend | HTML, CSS, JavaScript |
| Server | Uvicorn |
| Environment Management | Python dotenv |

## 🏗️ Project Architecture

```text
              User
                |
                v
          Web Interface
                |
                v
            FastAPI
                |
                v
         Input Validation
                |
                v
          LangChain
                |
                v
          Groq LLM
       (GPT-OSS 120B)
                |
                v
       Structured JSON Output
                |
                v
        Content Processing
                |
                v
          python-pptx
                |
                v
       PowerPoint Generation
                |
                v
          .pptx File
                |
                v
        Download Presentation
```

## 📂 Project Structure

```text
ppt_Agent/
│
├── ppt-frontend/
│   └── Frontend application
│
├── static/
│   └── CSS, JavaScript and static assets
│
├── generated/
│   └── Generated PowerPoint files
│
├── app.py
│   └── FastAPI application and API endpoints
│
├── model.py
│   └── LLM integration and PPT generation logic
│
├── req.txt
│   └── Python dependencies
│
├── .gitignore
└── README.md
```

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/silintsarojkumar/ppt_Agent.git

cd ppt_Agent
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment.

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r req.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root directory.

```env
GROQ_API_KEY=your_groq_api_key
```

Get your API key from [Groq Console](https://console.groq.com/).

### 5. Run the Application

Start the FastAPI server:

```bash
uvicorn app:app --reload
```

The application will be available at:

```text
http://127.0.0.1:8000
```

## 🔌 API Documentation

FastAPI provides interactive API documentation.

```text
http://127.0.0.1:8000/docs
```

### Generate Presentation

**Endpoint:** `POST /generate`

Request body:

```json
{
  "topic": "Artificial Intelligence",
  "slide_count": 5
}
```

Parameters:

| Parameter | Type | Description |
|---|---|---|
| topic | String | Presentation topic (3–200 characters) |
| slide_count | Integer | Number of slides (3–15) |

**Response:** A downloadable PowerPoint `.pptx` file.

### Available Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Web application interface |
| POST | `/generate` | Generate and download presentation |

## 💡 Example Use Cases

**1. Educational Presentations**

Generate presentations about Machine Learning, Deep Learning, Python, and Data Science.

**2. Business Presentations**

Create presentations for business strategies, marketing plans, and company profiles.

**3. Technical Presentations**

Generate slides about software development, cloud computing, AI, and emerging technologies.

**4. Academic Presentations**

Prepare structured presentations for academic topics and project discussions.

## 🎯 Learning Outcomes

Building this project provided practical experience in:

- Integrating Large Language Models into real-world applications.
- Using LangChain for LLM integration.
- Prompt engineering for structured JSON generation.
- Developing REST APIs with FastAPI.
- Validating requests using Pydantic.
- Generating editable PowerPoint files programmatically.
- Handling AI-generated responses and parsing JSON.
- Building an end-to-end Generative AI application.

## 🔮 Future Improvements

- Add AI-generated images for individual slides.
- Support custom PowerPoint templates.
- Introduce multiple presentation themes.
- Add charts, tables, and data visualizations.
- Implement presentation outline editing.
- Add PDF export functionality.
- Introduce multi-agent workflows for research, content generation, and slide design.
- Add presentation quality evaluation.

## 👨‍💻 Author

**Saroj Kumar**

B.Tech – Computer Science & Engineering (AI & ML)

- GitHub: [@silintsarojkumar](https://github.com/silintsarojkumar)
- LinkedIn: [Saroj Kumar](https://www.linkedin.com/in/sarojkumariitm/)
- Portfolio: [sarojkumar.vercel.app](https://sarojkumar.vercel.app/)

---

⭐ If you find this project interesting, consider giving the repository a star!

**Built with Python, LangChain, Groq, and Generative AI.**
