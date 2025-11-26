'use client';

import React, { useEffect } from 'react';
import { useParams } from 'next/navigation';
import ChatWindow from '@/components/chat/ChatWindow';
import CodeEditor from '@/components/editor/CodeEditor';
import FileTree from '@/components/editor/FileTree';
import BrowserPreview from '@/components/preview/BrowserPreview';
import { useProjectStore } from '@/stores/projectStore';
import { projectsApi } from '@/lib/api';

export default function WorkspacePage() {
  const params = useParams();
  const projectId = params.projectId as string;
  const { currentProject, setCurrentProject } = useProjectStore();

  useEffect(() => {
    loadProject();
  }, [projectId]);

  const loadProject = async () => {
    try {
      const project = await projectsApi.get(projectId);
      setCurrentProject(project);
    } catch (error) {
      console.error('Failed to load project:', error);
    }
  };

  return (
    <div className="h-screen flex flex-col">
      {/* Header */}
      <header className="h-14 border-b flex items-center px-4 bg-background">
        <h1 className="text-xl font-semibold">
          {currentProject?.name || 'Loading...'}
        </h1>
      </header>

      {/* Main Workspace */}
      <div className="flex-1 flex overflow-hidden">
        {/* Left Sidebar - File Tree */}
        <div className="w-64 border-r flex flex-col bg-background">
          <div className="p-2 border-b font-semibold text-sm">Files</div>
          <FileTree projectId={projectId} />
        </div>

        {/* Center - Editor & Preview */}
        <div className="flex-1 flex flex-col">
          {/* Editor */}
          <div className="flex-1 border-b">
            <CodeEditor projectId={projectId} />
          </div>

          {/* Preview */}
          <div className="h-80">
            <BrowserPreview projectId={projectId} />
          </div>
        </div>

        {/* Right Sidebar - Chat */}
        <div className="w-96 border-l bg-background">
          <div className="p-2 border-b font-semibold text-sm">AI Assistant</div>
          <div className="h-[calc(100vh-8rem)]">
            <ChatWindow projectId={projectId} />
          </div>
        </div>
      </div>
    </div>
  );
}
