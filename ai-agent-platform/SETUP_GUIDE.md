# 🚀 Quick Setup Guide

## Prerequisites Checklist

- [ ] Node.js 20+ installed
- [ ] Python 3.11+ installed
- [ ] MongoDB installed or Docker
- [ ] Anthropic API Key

## 5-Minute Setup

### 1. Get API Key

Go to https://console.anthropic.com and:
1. Sign up or log in
2. Go to API Keys
3. Create a new API key
4. Copy it (starts with `sk-ant-`)

### 2. Backend Setup

```bash
cd backend

# Create virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Setup environment
cp .env.example .env
nano .env  # or use any editor

# Add your API key:
# ANTHROPIC_API_KEY=sk-ant-your-key-here

# Start MongoDB (if using Docker)
docker run -d -p 27017:27017 --name mongodb mongo:7.0

# Run backend
uvicorn app.main:app --reload --port 8000
```

### 3. Frontend Setup

Open a new terminal:

```bash
cd frontend

# Install dependencies
npm install

# Setup environment
cp .env.local.example .env.local

# Run frontend
npm run dev
```

### 4. Access the App

Open your browser:
- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs

## First Steps

1. **Create a Project**
   - Click "Get Started"
   - Click "New Project"
   - Enter "My First App"

2. **Chat with E1**
   - Try: "Create a simple todo list app with React"
   - Watch E1 build the app for you!

3. **Edit Code**
   - Click files in the file tree
   - Edit in the Monaco editor
   - Changes auto-save

## Common Issues

### Port Already in Use

**Error**: `Address already in use`

**Solution**:
```bash
# Find process using port 8000
lsof -i :8000
# Kill it
kill -9 <PID>
```

### MongoDB Connection Failed

**Error**: `Connection refused to MongoDB`

**Solution**:
```bash
# Check if MongoDB is running
docker ps

# If not, start it
docker start mongodb

# Or run new container
docker run -d -p 27017:27017 --name mongodb mongo:7.0
```

### Module Not Found

**Error**: `Module 'anthropic' not found`

**Solution**:
```bash
cd backend
pip install -r requirements.txt
```

### TypeScript Errors

**Solution**:
```bash
cd frontend
rm -rf node_modules package-lock.json
npm install
```

## Using Docker (Alternative)

If you prefer Docker:

```bash
# Create backend/.env with your API key first!

# Start everything
docker-compose up -d

# View logs
docker-compose logs -f

# Stop everything
docker-compose down
```

## Testing the Setup

### Test Backend

```bash
curl http://localhost:8000/health
# Should return: {"status":"healthy","database":"connected"}
```

### Test Frontend

Open http://localhost:3000 - you should see the landing page.

### Test Chat

1. Create a new project
2. Send a message: "Hello E1"
3. E1 should respond

## Next Steps

- Read the main [README.md](README.md) for detailed documentation
- Try example prompts from the Usage section
- Explore the API docs at http://localhost:8000/docs
- Check out the code structure

## Need Help?

- Check troubleshooting in README.md
- Review backend logs: `docker-compose logs backend`
- Review frontend logs in terminal
- Make sure all environment variables are set

---

Happy building! 🎉
