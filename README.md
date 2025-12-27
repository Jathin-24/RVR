# RVR & JC College - RAG Document Chatbot

An AI-powered document retrieval and question-answering system built for RVR & JC College of Engineering to enable intelligent search and querying of institutional documents (circulars, notices, reports).

## 🌟 Features

### Core Functionality
- **Document Upload & Processing**: Upload TXT, PDF, and DOCX files with automatic text extraction and intelligent chunking
- **Semantic Search**: Vector-based similarity search using Google Gemini embeddings
- **AI-Powered Answers**: Natural language question answering with source attribution
- **Role-Based Access Control (RBAC)**: Three-tier permission system (Super Admin, Admin, User)
- **Shared Knowledge Base**: All users can query documents; only admins can upload/delete

### Security & Authentication
- JWT-based authentication with secure password hashing (bcrypt)
- Protected API endpoints with role-based authorization
- First registered user automatically becomes Super Admin
- User role management (Super Admin only)

### User Experience
- Modern, responsive React UI with Tailwind CSS
- Real-time chat interface with message history
- Document management sidebar with upload progress
- Source citation with relevance scores
- Admin panel for user management

## 🏗️ Architecture

### Backend (Python/FastAPI)
- **Framework**: FastAPI with async support
- **Database**: SQLite (development) / PostgreSQL (production)
- **Vector Store**: ChromaDB for local vector storage
- **AI Model**: Google Gemini API (embeddings + generation)
- **Authentication**: JWT tokens with role-based middleware

### Frontend (React)
- **Framework**: React 18 with Vite
- **Styling**: Tailwind CSS
- **Routing**: React Router v6
- **HTTP Client**: Axios with interceptors
- **State Management**: Context API

## 📋 Prerequisites

- Python 3.8+
- Node.js 16+
- Google Gemini API key ([Get one here](https://makersuite.google.com/app/apikey))

## 🚀 Setup Instructions

### Backend Setup

1. **Navigate to backend directory**:
   ```bash
   cd backend
   ```

2. **Create virtual environment**:
   ```bash
   python -m venv venv
   
   # Windows
   venv\Scripts\activate
   
   # Linux/Mac
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**:
   ```bash
   # Copy example env file
   copy .env.example .env
   
   # Edit .env and add your Gemini API key
   # GEMINI_API_KEY=your-api-key-here
   ```

5. **Run the backend server**:
   ```bash
   python app.py
   ```
   
   The backend will start on `http://localhost:8000`
   - API docs: `http://localhost:8000/docs`

### Frontend Setup

1. **Navigate to frontend directory** (in a new terminal):
   ```bash
   cd frontend
   ```

2. **Install dependencies**:
   ```bash
   npm install
   ```

3. **Configure environment** (optional):
   ```bash
   copy .env.example .env
   ```

4. **Run the development server**:
   ```bash
   npm run dev
   ```
   
   The frontend will start on `http://localhost:5173`

## 👥 User Roles & Permissions

### Super Admin
- **First registered user** automatically gets this role
- Can upload and delete documents
- Can query documents
- **Can manage user roles** (promote/demote users)
- Access to admin panel

### Admin
- Can upload and delete documents
- Can query documents
- Cannot manage user roles

### User (Default)
- **Read-only access**
- Can only query documents
- Cannot upload or delete documents

## 📚 Usage Guide

### First Time Setup

1. **Register the first user** - This user becomes Super Admin
2. **Login** with your credentials
3. **Upload documents** (Admin/Super Admin only)
4. **Start asking questions!**

### Uploading Documents

1. Click **"Upload Document"** button in the sidebar (Admin/Super Admin only)
2. Select a TXT, PDF, or DOCX file (max 10MB)
3. Wait for processing (extraction → chunking → embedding → storage)
4. Document appears in the sidebar

### Asking Questions

1. Type your question in the chat input
2. Press **Send** or hit Enter
3. AI searches through all uploaded documents
4. Receive answer with source citations and relevance scores

### Managing Users (Super Admin Only)

1. Click **"Manage Users"** button in header
2. View all registered users with their roles
3. Change user roles using the dropdown
4. Users can be promoted to Admin or demoted to User

## 🔧 Configuration

### Backend Environment Variables

```env
DATABASE_URL=sqlite:///./rag_chatbot.db
JWT_SECRET=your-secret-key-change-this-in-production
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=1440
GEMINI_API_KEY=your-gemini-api-key-here
MAX_FILE_SIZE=10485760
ALLOWED_EXTENSIONS=txt,pdf,docx
CHROMA_PERSIST_DIRECTORY=./chroma_db
```

### Frontend Environment Variables

```env
VITE_API_URL=http://localhost:8000
```

## 📖 API Documentation

See [API_DOCUMENTATION.md](API_DOCUMENTATION.md) for detailed API endpoint documentation.

## 🗂️ Project Structure

```
RVR/
├── backend/
│   ├── app.py                 # FastAPI application
│   ├── config.py              # Configuration management
│   ├── requirements.txt       # Python dependencies
│   ├── models/                # Database models
│   ├── auth/                  # Authentication & security
│   ├── routes/                # API endpoints
│   └── services/              # Business logic services
│
├── frontend/
│   ├── src/
│   │   ├── components/        # React components
│   │   ├── pages/             # Page components
│   │   ├── context/           # React context
│   │   ├── services/          # API service layer
│   │   └── App.jsx            # Main app component
│   ├── package.json
│   └── vite.config.js
│
└── README.md
```

## 🧪 Testing

### Backend API Testing

```bash
# Register first user (becomes super_admin)
curl -X POST http://localhost:8000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email":"admin@rvr.edu","password":"admin123","name":"Admin User"}'

# Login
curl -X POST http://localhost:8000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"admin@rvr.edu","password":"admin123"}'
```

### Frontend Testing

1. Open browser to `http://localhost:5173`
2. Register a new user
3. Upload sample documents
4. Test querying functionality
5. Test role management (if super_admin)

## 🚀 Deployment

### Production Considerations

1. **Database**: Migrate from SQLite to PostgreSQL
   ```env
   DATABASE_URL=postgresql://user:password@localhost/rag_chatbot
   ```

2. **Security**:
   - Change `JWT_SECRET` to a strong random value
   - Use HTTPS in production
   - Set proper CORS origins

3. **Vector Database**: Consider Pinecone for cloud deployment

4. **Environment Variables**: Use proper secrets management

## 🛠️ Troubleshooting

### Backend Issues

**Error: "Could not validate credentials"**
- Check if JWT_SECRET is set correctly
- Verify token is being sent in Authorization header

**Error: "Failed to generate embedding"**
- Verify GEMINI_API_KEY is correct
- Check API quota limits

### Frontend Issues

**CORS errors**
- Ensure backend CORS is configured for frontend URL
- Check VITE_API_URL in .env

**Upload fails**
- Check file size (max 10MB)
- Verify file type (txt, pdf, docx only)
- Ensure user has admin privileges

## 📝 License

This project is created for RVR & JC College of Engineering.

## 🤝 Contributing

This is an institutional project. For questions or contributions, contact the development team.

## 📧 Support

For issues or questions, please contact the college IT department.

---

**Built with ❤️ for RVR & JC College of Engineering**
