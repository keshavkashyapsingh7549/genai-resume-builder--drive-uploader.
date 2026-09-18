# AI Resume Builder

> An AI-powered conversational resume builder that collects user information through a chat-based interface, generates a professional resume, and uploads the final PDF directly to Google Drive.

## 📌 Overview

AI Resume Builder simplifies the resume creation process by interacting with the user through a conversational interface.

Instead of filling out a long resume form, the application asks questions step-by-step, collects the required information, generates a structured resume, converts it into PDF format, and allows the user to upload the generated resume to Google Drive.

## ✨ Features

* 💬 Conversational resume creation
* 🤖 AI-assisted question and information collection
* 📝 Structured resume generation
* 📄 PDF resume generation
* ☁️ Google Drive upload
* 🔐 Environment-based API key configuration
* 🎨 User-friendly interface
* ⚡ Fast resume generation workflow

## 🏗️ Application Workflow

```text
User
  ↓
Chat Interface
  ↓
AI asks questions
  ↓
User provides information
  ↓
Resume data collected
  ↓
Resume generation
  ↓
PDF creation
  ↓
Google Drive Upload
  ↓
Resume stored in user's Drive
```

## 🛠️ Tech Stack

### Frontend

* Streamlit

### Backend

* FastAPI

### AI

* Groq LLM API

### PDF Generation

* ReportLab

### Cloud Storage

* Google Drive API

### Programming Language

* Python

## 📂 Project Structure

```text
AI-Resume-Builder/
│
├── frontend/
│   └── ...
│
├── backend/
│   └── ...
│
├── resume_generator/
│   └── ...
│
├── google_drive/
│   └── ...
│
├── requirements.txt
├── .gitignore
├── .env.example
└── README.md
```

> Update this structure according to the actual folders and files in the project.

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone <YOUR-GITHUB-REPOSITORY-URL>
```

### 2. Navigate to the project

```bash
cd AI-Resume-Builder
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

## 🔐 Environment Variables

Create a `.env` file in the project directory.

Example:

```env
GROQ_API_KEY=your_groq_api_key
```

Configure the required Google Drive credentials according to the application's authentication setup.

### ⚠️ Security

**Never commit API keys, passwords, tokens, or private credentials to GitHub.**

Add sensitive files such as `.env` to `.gitignore`.

## ▶️ Running the Application

### Start the backend

```bash
uvicorn main:app --reload
```

### Start the Streamlit frontend

```bash
streamlit run app.py
```

> Update the commands above according to your actual project entry points.

## 💬 How It Works

### Step 1 — Start the conversation

The user starts the resume-building process through the chat interface.

### Step 2 — Information collection

The AI asks questions about information such as:

* Personal details
* Education
* Skills
* Projects
* Experience
* Certifications
* Achievements
* Career information

### Step 3 — Resume generation

The collected information is structured into a professional resume format.

### Step 4 — PDF generation

The application generates the completed resume as a PDF using ReportLab.

### Step 5 — Google Drive upload

The generated PDF is uploaded to Google Drive through the Google Drive API.

## 📄 Resume Generation

The application converts structured user information into a formatted PDF resume.

The generated document can contain sections such as:

```text
Personal Information
Education
Skills
Projects
Experience
Certifications
Achievements
```

## ☁️ Google Drive Integration

The application integrates with Google Drive to upload the generated resume.

```text
Generated Resume
      ↓
PDF File
      ↓
Google Drive API
      ↓
Google Drive
```

## 🧪 Testing

Testing should cover important application components such as:

* User input validation
* AI response handling
* Resume data extraction
* PDF generation
* Google Drive upload
* API error handling

Run tests using:

```bash
pytest
```

> Add project-specific tests as the application evolves.

## ⚠️ Error Handling

The application should gracefully handle situations such as:

* Missing API keys
* Invalid user input
* AI/API failures
* PDF generation errors
* Google Drive authentication errors
* Failed file uploads

## 📸 Screenshots

Add screenshots of the main application here.

### Chat Interface

```text
Add screenshot here
```

### Resume Preview

```text
Add screenshot here
```

### Google Drive Upload

```text
Add screenshot here
```

## 🎥 Demo

**Live Demo:** Add your deployed application URL here.

**Demo Video:** Add your demonstration video here.

## 🔒 Security Considerations

* API keys are stored using environment variables.
* Sensitive credentials are excluded from version control.
* Google authentication credentials should never be committed publicly.
* User-provided information should be handled carefully.

## 🚧 Challenges

Some of the technical challenges involved in building the application include:

* Designing a conversational flow for collecting resume information
* Structuring unorganized user responses
* Generating consistent resume content
* Converting structured information into a professional PDF
* Integrating Google Drive authentication
* Handling API failures and invalid inputs

## 📚 What I Learned

Through this project, I worked with:

* Conversational AI workflows
* LLM API integration
* Backend API development
* PDF generation
* Google Drive API integration
* Environment variable management
* Frontend/backend integration
* Building an end-to-end application

## 🔮 Future Improvements

* Resume template selection
* Multiple resume designs
* Resume preview before PDF generation
* Resume editing through chat
* Authentication and user accounts
* Resume version management
* Improved validation
* Automated testing
* CI/CD pipeline
* Deployment with production-grade infrastructure

## 🤝 Contributing

Contributions, suggestions and improvements are welcome.

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test your changes
5. Create a Pull Request

## 📄 License

This project is currently intended as a personal/portfolio project.

## 👨‍💻 Author

**Keshav Kumar**

B.Tech Information Technology Student

Interested in Software Engineering, Backend Development, AI/ML and Generative AI.
