# Quick Start Guide - RVR & JC College RAG Chatbot

## Prerequisites
- Python 3.8+ installed
- Node.js 16+ installed
- Google Gemini API key ([Get free key](https://makersuite.google.com/app/apikey))

## Step 1: Backend Setup (5 minutes)

### 1.1 Open Terminal/Command Prompt
Navigate to the backend directory:
```bash
cd c:\Users\user\Documents\RVR\backend
```

### 1.2 Create Virtual Environment
```bash
python -m venv venv
```

### 1.3 Activate Virtual Environment
**Windows:**
```bash
venv\Scripts\activate
```

**Linux/Mac:**
```bash
source venv/bin/activate
```

### 1.4 Install Dependencies
```bash
pip install -r requirements.txt
```

### 1.5 Configure Environment
1. Copy the example environment file:
   ```bash
   copy .env.example .env
   ```

2. Open `.env` file and add your Gemini API key:
   ```env
   GEMINI_API_KEY=your-actual-api-key-here
   ```

### 1.6 Start Backend Server
```bash
python app.py
```

✅ Backend should now be running on http://localhost:8000
✅ API docs available at http://localhost:8000/docs

---

## Step 2: Frontend Setup (3 minutes)

### 2.1 Open New Terminal
Navigate to the frontend directory:
```bash
cd c:\Users\user\Documents\RVR\frontend
```

### 2.2 Install Dependencies
```bash
npm install
```

### 2.3 Start Development Server
```bash
npm run dev
```

✅ Frontend should now be running on http://localhost:5173

---

## Step 3: First Use (2 minutes)

### 3.1 Open Browser
Navigate to: http://localhost:5173

### 3.2 Register First User
1. Click "Register here"
2. Fill in:
   - Name: Your Name
   - Email: your.email@rvr.edu
   - Password: (minimum 6 characters)
   - Confirm Password: (same as above)
3. Click "Register"

✅ You are now logged in as **Super Admin** (first user gets this role automatically)

### 3.3 Upload Your First Document
1. Click "Upload Document" button in the sidebar
2. Select a TXT, PDF, or DOCX file (max 10MB)
3. Wait for processing (extraction → chunking → embedding)
4. Document appears in the sidebar

### 3.4 Ask Your First Question
1. Type a question in the chat input
2. Press "Send" or hit Enter
3. AI searches through uploaded documents
4. Receive answer with source citations

---

## Common Issues & Solutions

### Backend Issues

**Error: "No module named 'fastapi'"**
- Solution: Make sure virtual environment is activated and dependencies installed
  ```bash
  venv\Scripts\activate
  pip install -r requirements.txt
  ```

**Error: "Could not configure Gemini API"**
- Solution: Check that GEMINI_API_KEY is set in `.env` file
- Get API key from: https://makersuite.google.com/app/apikey

### Frontend Issues

**Error: "npm: command not found"**
- Solution: Install Node.js from https://nodejs.org/

**Error: "Cannot connect to backend"**
- Solution: Make sure backend is running on port 8000
- Check that VITE_API_URL in `.env` is correct

**CORS errors in browser console**
- Solution: Backend CORS is already configured for localhost:5173
- Make sure both servers are running

---

## User Roles Explained

### Super Admin (You - First User)
- ✅ Upload documents
- ✅ Delete documents
- ✅ Query documents
- ✅ Manage user roles
- ✅ Access admin panel

### Admin (Promoted by Super Admin)
- ✅ Upload documents
- ✅ Delete documents
- ✅ Query documents
- ❌ Cannot manage user roles

### User (Default for New Users)
- ❌ Cannot upload documents
- ❌ Cannot delete documents
- ✅ Can query documents (read-only)

---

## Managing Users (Super Admin Only)

1. Click "Manage Users" button in the header
2. View all registered users
3. Use dropdown to change user roles:
   - Promote to Admin: Can upload/delete documents
   - Demote to User: Read-only access
   - Promote to Super Admin: Full access (use carefully!)

---

## Supported Document Types

- **TXT**: Plain text files
- **PDF**: PDF documents (text will be extracted)
- **DOCX**: Microsoft Word documents

Maximum file size: **10MB**

---

## Tips for Best Results

### Document Upload
- Upload institutional documents (circulars, notices, reports)
- Use descriptive filenames
- Ensure documents contain searchable text (not scanned images)

### Asking Questions
- Be specific in your questions
- Ask about information likely to be in the documents
- Use natural language (e.g., "What are the upcoming events?")
- The AI will cite sources with relevance scores

### Example Questions
- "What are the placement statistics for 2024?"
- "When is the annual day celebration?"
- "What are the eligibility criteria for scholarships?"
- "List all upcoming technical events"

---

## Next Steps

1. **Register More Users**: Share the registration link with colleagues
2. **Upload Documents**: Add institutional circulars, notices, reports
3. **Promote Admins**: Give upload permissions to trusted users
4. **Start Querying**: Test the system with real questions

---

## Need Help?

- **API Documentation**: See `API_DOCUMENTATION.md`
- **Full README**: See `README.md`
- **Walkthrough**: See `.gemini/antigravity/brain/.../walkthrough.md`

---

**🎓 Built for RVR & JC College of Engineering**
