# 🏗️ Architecture Documentation

## System Overview

The AI Agent Platform is a full-stack application that enables users to build applications through natural language conversations with an AI agent powered by Claude.

```
┌─────────────┐      ┌─────────────┐      ┌─────────────┐
│   Browser   │◄────►│   Next.js   │◄────►│   FastAPI   │
│  (Client)   │      │  Frontend   │      │   Backend   │
└─────────────┘      └─────────────┘      └──────┬──────┘
                                                  │
                                                  ▼
                     ┌──────────────────────────────────┐
                     │                                  │
                     │  ┌──────────┐    ┌───────────┐  │
                     │  │ MongoDB  │    │ Claude AI │  │
                     │  │ Database │    │    API    │  │
                     │  └──────────┘    └───────────┘  │
                     │                                  │
                     └──────────────────────────────────┘
```

## Frontend Architecture

### Technology Stack

- **Framework**: Next.js 14 (App Router)
- **Language**: TypeScript
- **Styling**: Tailwind CSS
- **State Management**: Zustand
- **Code Editor**: Monaco Editor
- **UI Components**: Shadcn/ui + Radix UI

### Directory Structure

```
frontend/src/
├── app/                    # Next.js App Router
│   ├── layout.tsx         # Root layout
│   ├── page.tsx           # Landing page
│   ├── projects/
│   │   └── page.tsx       # Projects list
│   └── workspace/
│       └── [projectId]/
│           └── page.tsx   # Main workspace
│
├── components/
│   ├── ui/                # Base UI components (Shadcn)
│   │   └── button.tsx
│   ├── chat/              # Chat components
│   │   ├── ChatWindow.tsx
│   │   ├── MessageBubble.tsx
│   │   └── InputArea.tsx
│   ├── editor/            # Code editor components
│   │   ├── CodeEditor.tsx
│   │   └── FileTree.tsx
│   └── preview/           # Preview components
│       └── BrowserPreview.tsx
│
├── stores/                # Zustand stores
│   ├── chatStore.ts       # Chat state
│   ├── projectStore.ts    # Project state
│   └── editorStore.ts     # Editor state
│
├── lib/                   # Utilities
│   ├── api.ts            # API client
│   └── utils.ts          # Helper functions
│
└── types/                # TypeScript types
    └── index.ts
```

### State Management

**Zustand Stores:**

1. **chatStore**: Manages chat messages and loading state
2. **projectStore**: Manages current project and projects list
3. **editorStore**: Manages open files and active file

### Component Flow

```
WorkspacePage
├── FileTree (left sidebar)
│   └── Opens files in editor
├── CodeEditor (center)
│   └── Monaco editor with tabs
├── BrowserPreview (bottom)
│   └── Live iframe preview
└── ChatWindow (right sidebar)
    ├── MessageBubble (messages)
    └── InputArea (input)
```

## Backend Architecture

### Technology Stack

- **Framework**: FastAPI
- **Language**: Python 3.11
- **Database**: MongoDB (Motor for async)
- **AI**: Anthropic Claude API
- **Validation**: Pydantic

### Directory Structure

```
backend/app/
├── main.py                # FastAPI application
├── config.py             # Settings and configuration
│
├── routers/              # API endpoints
│   ├── projects.py       # Project CRUD
│   ├── chat.py          # Chat endpoints
│   └── files.py         # File operations
│
├── services/            # Business logic
│   ├── agent_service.py      # Main AI agent orchestrator
│   ├── claude_service.py     # Claude API integration
│   ├── project_service.py    # Project management
│   └── file_service.py       # File operations
│
├── tools/               # AI Agent tools
│   ├── base_tool.py          # Base tool class
│   ├── file_tools.py         # File operations tools
│   ├── bash_tool.py          # Bash execution
│   ├── search_tool.py        # Web search
│   └── screenshot_tool.py    # Screenshot capture
│
├── models/              # Database models
│   ├── project.py
│   ├── chat.py
│   ├── file.py
│   └── user.py
│
├── schemas/             # Pydantic schemas
│   └── tool.py          # Tool definitions
│
└── utils/               # Utilities
    └── prompts.py       # System prompts
```

### Request Flow

```
1. Client Request
   ↓
2. FastAPI Router (routers/chat.py)
   ↓
3. Agent Service (services/agent_service.py)
   ↓
4. Claude Service (services/claude_service.py)
   ├─→ Claude API
   ↓
5. Tool Execution (if needed)
   ├─→ File Tools
   ├─→ Bash Tool
   └─→ Other Tools
   ↓
6. Response to Client
```

### AI Agent System

#### Tool Architecture

```python
BaseTool (Abstract)
├── CreateFileTool
├── EditFileTool
├── ReadFileTool
├── ListFilesTool
├── BashTool
├── WebSearchTool
└── ScreenshotTool
```

**Tool Execution Flow:**

1. User sends message
2. Claude API receives message with tool definitions
3. Claude decides to use tool(s)
4. AgentService executes tool
5. Tool returns result
6. Result sent back to Claude
7. Claude continues conversation
8. Final response sent to user

#### System Prompt

The system prompt defines E1's personality and capabilities:

```
- Role: AI agent for building full-stack apps
- Capabilities: File operations, bash commands, web search
- Workflow: Understand → Plan → Frontend → Backend → Test
- Best practices: Clean code, TypeScript, error handling
```

## Database Schema

### Collections

**projects:**
```javascript
{
  _id: ObjectId,
  name: String,
  description: String,
  user_id: String,
  created_at: DateTime,
  updated_at: DateTime,
  tech_stack: [String],
  status: String  // 'active' | 'archived'
}
```

**messages:**
```javascript
{
  _id: ObjectId,
  project_id: String,
  role: String,  // 'user' | 'assistant' | 'system'
  content: String,
  tool_calls: [Object],
  tool_results: [Object],
  created_at: DateTime
}
```

## API Design

### REST Endpoints

**Projects:**
```
GET    /api/projects           # List projects
POST   /api/projects           # Create project
GET    /api/projects/{id}      # Get project
PUT    /api/projects/{id}      # Update project
DELETE /api/projects/{id}      # Delete project
```

**Chat:**
```
POST   /api/chat/{project_id}         # Send message
POST   /api/chat/{project_id}/stream  # Stream response
WS     /api/chat/ws/{project_id}      # WebSocket
```

**Files:**
```
GET    /api/files/{project_id}/tree           # Get file tree
GET    /api/files/{project_id}/{path}         # Read file
POST   /api/files/{project_id}                # Create file
PUT    /api/files/{project_id}/{path}         # Update file
DELETE /api/files/{project_id}/{path}         # Delete file
```

### WebSocket Protocol

**Client → Server:**
```json
{
  "type": "chat",
  "message": "Create a todo app"
}
```

**Server → Client:**
```json
{
  "type": "text",
  "content": "I'll create a todo app..."
}

{
  "type": "tool_start",
  "tool_name": "create_file"
}

{
  "type": "tool_result",
  "tool_name": "create_file",
  "result": {...}
}

{
  "type": "done"
}
```

## Security Considerations

### Current Implementation

- No authentication (development mode)
- Mock user ID
- No rate limiting
- Direct database access

### Production Requirements

1. **Authentication**
   - JWT-based auth
   - Secure cookie storage
   - Refresh token rotation

2. **Authorization**
   - Project ownership checks
   - Role-based access control

3. **Input Validation**
   - Pydantic models for all inputs
   - File path sanitization
   - Command injection prevention

4. **Rate Limiting**
   - Per-user rate limits
   - Claude API usage tracking
   - Cost management

5. **Data Protection**
   - Encrypt sensitive data
   - Secure file storage
   - Environment variable management

## Performance Optimization

### Frontend

- Code splitting (Next.js automatic)
- Monaco editor lazy loading
- Virtual scrolling for file tree
- Debounced auto-save

### Backend

- Async/await throughout
- MongoDB indexing on user_id, project_id
- Connection pooling
- Response caching (future)

### Database

**Indexes:**
```javascript
// projects collection
{ user_id: 1, created_at: -1 }

// messages collection
{ project_id: 1, created_at: -1 }
```

## Deployment Architecture

### Development

```
Local Machine
├── Frontend: localhost:3000
├── Backend: localhost:8000
└── MongoDB: localhost:27017
```

### Production (Recommended)

```
                    ┌──────────────┐
                    │   Cloudflare │
                    │      CDN     │
                    └──────┬───────┘
                           │
                    ┌──────▼───────┐
                    │    Vercel    │
                    │   Frontend   │
                    └──────┬───────┘
                           │
                    ┌──────▼───────┐
                    │   Railway    │
                    │   Backend    │
                    └──────┬───────┘
                           │
                    ┌──────▼───────┐
                    │  MongoDB     │
                    │   Atlas      │
                    └──────────────┘
```

**Recommended Services:**
- Frontend: Vercel, Netlify
- Backend: Railway, Render, Fly.io
- Database: MongoDB Atlas
- CDN: Cloudflare

## Scalability

### Horizontal Scaling

- Stateless backend (can run multiple instances)
- Load balancer for backend
- MongoDB replica sets

### Vertical Scaling

- Increase backend resources for more concurrent requests
- Larger MongoDB instances for more data

### Caching Strategy

```
Client
  ↓ (check cache)
CDN Cache
  ↓ (miss)
Backend Cache (Redis)
  ↓ (miss)
Database
```

## Monitoring & Logging

### Metrics to Track

- API response times
- Claude API usage & cost
- Error rates
- Active users
- Project creation rate

### Logging

```python
# Backend
import logging

logger.info(f"User {user_id} created project {project_id}")
logger.error(f"Failed to execute tool: {error}")
```

### Recommended Tools

- **Logging**: Sentry, LogRocket
- **Monitoring**: New Relic, Datadog
- **Analytics**: Posthog, Mixpanel

## Testing Strategy

### Backend Tests

```python
# Unit tests
tests/
├── test_tools.py
├── test_services.py
└── test_routers.py

# Integration tests
integration_tests/
├── test_chat_flow.py
└── test_file_operations.py
```

### Frontend Tests

```typescript
// Unit tests
__tests__/
├── components/
│   ├── ChatWindow.test.tsx
│   └── CodeEditor.test.tsx
└── stores/
    └── chatStore.test.ts

// E2E tests
e2e/
├── chat.spec.ts
└── workspace.spec.ts
```

## Future Enhancements

1. **Real-time Collaboration**
   - Multiple users in same project
   - WebSocket-based sync

2. **Version Control**
   - Git integration
   - Commit history
   - Branch support

3. **Advanced AI Features**
   - Context-aware suggestions
   - Code review
   - Auto-testing

4. **Deployment Integration**
   - One-click deploy
   - Vercel/Netlify integration
   - Environment management

5. **Template System**
   - Pre-built templates
   - Community templates
   - Template marketplace

---

For questions about the architecture, please open an issue on GitHub.
