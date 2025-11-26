export interface Project {
  _id: string;
  name: string;
  description?: string;
  user_id: string;
  created_at: string;
  updated_at: string;
  tech_stack: string[];
  status: 'active' | 'archived';
}

export interface Message {
  id: string;
  role: 'user' | 'assistant' | 'system';
  content: string;
  tool_calls?: ToolCall[];
  created_at: string;
}

export interface ToolCall {
  name: string;
  input: Record<string, any>;
  result?: string;
}

export interface FileNode {
  name: string;
  type: 'file' | 'directory';
  path?: string;
  size?: number;
  children?: FileNode[];
}

export interface ChatState {
  messages: Message[];
  isLoading: boolean;
  addMessage: (message: Message) => void;
  setLoading: (loading: boolean) => void;
  clearMessages: () => void;
}

export interface ProjectState {
  currentProject: Project | null;
  projects: Project[];
  setCurrentProject: (project: Project | null) => void;
  setProjects: (projects: Project[]) => void;
}

export interface EditorState {
  openFiles: { path: string; content: string }[];
  activeFile: string | null;
  openFile: (path: string, content: string) => void;
  closeFile: (path: string) => void;
  setActiveFile: (path: string) => void;
  updateFileContent: (path: string, content: string) => void;
}
