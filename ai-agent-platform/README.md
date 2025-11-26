# 🚀 AI Agent Platform

A powerful platform for building full-stack applications with AI assistance. Similar to Emergent, this platform uses Claude AI to help you create complete applications through natural conversation.

## ✨ Features

- **AI-Powered Development**: Chat with E1, an AI agent that writes code for you
- **Full-Stack Support**: React, TypeScript, FastAPI, MongoDB
- **Live Code Editor**: Monaco editor with syntax highlighting
- **Real-Time Preview**: See your app as it's being built
- **File Management**: Complete file tree and editing capabilities
- **Tool Integration**: File operations, bash commands, web search

## 🏗️ Architecture

```
ai-agent-platform/
├── frontend/          # Next.js 14 + TypeScript
│   ├── src/
│   │   ├── app/       # Pages and layouts
│   │   ├── components/ # UI components
│   │   ├── stores/    # Zustand state management
│   │   └── lib/       # Utilities and API client
│   └── package.json
│
├── backend/           # FastAPI + Python
│   ├── app/
│   │   ├── routers/   # API endpoints
│   │   ├── services/  # Business logic
│   │   ├── tools/     # AI agent tools
│   │   └── models/    # Data models
│   └── requirements.txt
│
└── docker-compose.yml # Container orchestration
```

## 🚦 Quick Start

### Prerequisites

- Node.js 20+
- Python 3.11+
- MongoDB 7.0+
- Anthropic API Key

### Option 1: Docker (Recommended)

1. **Clone the repository**
```bash
git clone <your-repo>
cd ai-agent-platform
```

2. **Set up environment variables**

Backend (.env):
```bash
cp backend/.env.example backend/.env
# Edit backend/.env and add your ANTHROPIC_API_KEY
```

Frontend (.env.local):
```bash
cp frontend/.env.local.example frontend/.env.local
```

3. **Run with Docker Compose**
```bash
docker-compose up -d
```

4. **Access the application**
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs

### Option 2: Manual Setup

#### Backend Setup

1. **Install dependencies**
```bash
cd backend
pip install -r requirements.txt
```

2. **Set environment variables**
```bash
cp .env.example .env
# Edit .env and add your ANTHROPIC_API_KEY
```

3. **Start MongoDB**
```bash
# Using Docker
docker run -d -p 27017:27017 --name mongodb mongo:7.0

# Or install locally
mongod
```

4. **Run the backend**
```bash
uvicorn app.main:app --reload --port 8000
```

#### Frontend Setup

1. **Install dependencies**
```bash
cd frontend
npm install
```

2. **Set environment variables**
```bash
cp .env.local.example .env.local
```

3. **Run the frontend**
```bash
npm run dev
```

4. **Access the application**
- Frontend: http://localhost:3000
- Backend: http://localhost:8000

## 📖 Usage

### Creating Your First Project

1. Go to http://localhost:3000
2. Click "Get Started" or "View Projects"
3. Click "New Project"
4. Enter a project name and click "Create"

### Chatting with E1

Once in the workspace:

1. Type your request in the chat (right panel)
   - Example: "Create a todo app with React"
   - Example: "Add a dark mode toggle"

2. E1 will:
   - Analyze your request
   - Create/edit files
   - Run necessary commands
   - Show you the results

3. View the code in the editor (center panel)

4. See the live preview (bottom center)

### Example Prompts

**Creating a new app:**
```
Create a simple blog homepage with:
- Header with logo and navigation
- Hero section
- Latest posts grid
- Footer
Use Tailwind CSS for styling
```

**Adding features:**
```
Add a contact form to the homepage with:
- Name, email, and message fields
- Form validation
- Submit button
Connect it to a FastAPI endpoint
```

**Fixing issues:**
```
The navbar is not responsive on mobile.
Make it collapse into a hamburger menu.
```

## 🛠️ Tech Stack

### Frontend
- **Framework**: Next.js 14 (App Router)
- **Language**: TypeScript
- **Styling**: Tailwind CSS
- **UI Components**: Shadcn/ui
- **Editor**: Monaco Editor
- **State Management**: Zustand
- **HTTP Client**: Axios

### Backend
- **Framework**: FastAPI
- **Language**: Python 3.11
- **Database**: MongoDB
- **AI**: Claude API (Anthropic)
- **Validation**: Pydantic

### Infrastructure
- **Containerization**: Docker
- **Orchestration**: Docker Compose

## 🔧 Configuration

### Environment Variables

#### Backend (.env)
```env
ANTHROPIC_API_KEY=sk-ant-xxx          # Required: Your Anthropic API key
E2B_API_KEY=xxx                       # Optional: For advanced code execution
MONGODB_URL=mongodb://localhost:27017  # MongoDB connection URL
DATABASE_NAME=ai_agent_platform        # Database name
CLAUDE_MODEL=claude-sonnet-4-20250514 # Claude model to use
MAX_TOKENS=8096                        # Max tokens per request
PROJECTS_DIR=./projects                # Where to store project files
```

#### Frontend (.env.local)
```env
NEXT_PUBLIC_API_URL=http://localhost:8000     # Backend API URL
NEXT_PUBLIC_WS_URL=ws://localhost:8000        # WebSocket URL
```

## 📚 API Documentation

### Projects API

- `GET /api/projects` - List all projects
- `POST /api/projects` - Create a new project
- `GET /api/projects/{id}` - Get project details
- `PUT /api/projects/{id}` - Update project
- `DELETE /api/projects/{id}` - Delete project

### Chat API

- `POST /api/chat/{project_id}` - Send a message
- `POST /api/chat/{project_id}/stream` - Stream responses
- `WS /api/chat/ws/{project_id}` - WebSocket connection

### Files API

- `GET /api/files/{project_id}/tree` - Get file tree
- `GET /api/files/{project_id}/{path}` - Read file
- `POST /api/files/{project_id}` - Create file
- `PUT /api/files/{project_id}/{path}` - Update file
- `DELETE /api/files/{project_id}/{path}` - Delete file

## 🤖 AI Agent Tools

E1 has access to the following tools:

1. **create_file** - Create new files
2. **edit_file** - Edit existing files
3. **read_file** - Read file contents
4. **list_files** - List directory contents
5. **execute_bash** - Run bash commands
6. **web_search** - Search the web
7. **screenshot** - Take screenshots (placeholder)

## 🔐 Security Notes

- Never commit `.env` files to git
- Use environment variables for all secrets
- The API currently uses a mock authentication system
- In production, implement proper JWT authentication
- Sanitize all user inputs
- Use parameterized queries for database operations

## 🐛 Troubleshooting

### Backend won't start
- Check if MongoDB is running
- Verify ANTHROPIC_API_KEY is set correctly
- Check if port 8000 is available

### Frontend won't connect
- Verify backend is running on port 8000
- Check NEXT_PUBLIC_API_URL in .env.local
- Clear browser cache and restart

### MongoDB connection issues
- Ensure MongoDB is running: `docker ps` or `mongod`
- Check MONGODB_URL in backend/.env
- Verify port 27017 is not blocked

### Chat not working
- Verify ANTHROPIC_API_KEY is valid
- Check Claude API quota
- Look for errors in backend logs

## 📝 Development

### Adding New Tools

1. Create a new tool in `backend/app/tools/`
2. Extend `BaseTool` class
3. Add tool definition to `schemas/tool.py`
4. Register in `AgentService`

Example:
```python
from .base_tool import BaseTool

class MyTool(BaseTool):
    async def execute(self, **kwargs):
        # Your logic here
        return self.format_success({"result": "success"})
```

### Adding New Routes

1. Create router in `backend/app/routers/`
2. Include in `main.py`

```python
from .routers import my_router
app.include_router(my_router.router)
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is licensed under the MIT License.

## 🙏 Acknowledgments

- [Anthropic](https://anthropic.com) for Claude API
- [FastAPI](https://fastapi.tiangolo.com/)
- [Next.js](https://nextjs.org/)
- [Shadcn/ui](https://ui.shadcn.com/)
- [Monaco Editor](https://microsoft.github.io/monaco-editor/)

## 💬 Support

For issues and questions:
- Create an issue on GitHub
- Check the documentation
- Review the troubleshooting section

## 🗺️ Roadmap

- [ ] User authentication and authorization
- [ ] E2B integration for secure code execution
- [ ] Multiple AI models support
- [ ] Version control integration
- [ ] Team collaboration features
- [ ] Deployment integration
- [ ] Template library
- [ ] Plugin system

---

Built with ❤️ using Claude AI
