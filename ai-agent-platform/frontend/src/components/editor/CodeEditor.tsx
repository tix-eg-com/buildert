'use client';

import React from 'react';
import Editor from '@monaco-editor/react';
import { useEditorStore } from '@/stores/editorStore';
import { filesApi } from '@/lib/api';
import { X } from 'lucide-react';

interface CodeEditorProps {
  projectId: string;
}

export default function CodeEditor({ projectId }: CodeEditorProps) {
  const { openFiles, activeFile, closeFile, setActiveFile, updateFileContent } =
    useEditorStore();

  const activeFileData = openFiles.find((f) => f.path === activeFile);

  const handleEditorChange = (value: string | undefined) => {
    if (activeFile && value !== undefined) {
      updateFileContent(activeFile, value);
      // Auto-save after 1 second of no typing
      debouncedSave(projectId, activeFile, value);
    }
  };

  // Simple debounce for auto-save
  let saveTimer: NodeJS.Timeout;
  const debouncedSave = (projectId: string, path: string, content: string) => {
    clearTimeout(saveTimer);
    saveTimer = setTimeout(async () => {
      try {
        await filesApi.update(projectId, path, content);
        console.log('File saved:', path);
      } catch (error) {
        console.error('Failed to save file:', error);
      }
    }, 1000);
  };

  const getLanguage = (filename: string): string => {
    const ext = filename.split('.').pop()?.toLowerCase();
    const langMap: Record<string, string> = {
      ts: 'typescript',
      tsx: 'typescript',
      js: 'javascript',
      jsx: 'javascript',
      json: 'json',
      css: 'css',
      html: 'html',
      py: 'python',
      md: 'markdown',
    };
    return langMap[ext || ''] || 'plaintext';
  };

  if (openFiles.length === 0) {
    return (
      <div className="flex items-center justify-center h-full bg-background">
        <div className="text-center text-muted-foreground">
          <p className="text-lg">No file open</p>
          <p className="text-sm mt-2">Select a file from the file tree to edit</p>
        </div>
      </div>
    );
  }

  return (
    <div className="flex flex-col h-full">
      {/* Tabs */}
      <div className="flex items-center gap-1 bg-muted/50 border-b px-2 py-1 overflow-x-auto">
        {openFiles.map((file) => (
          <div
            key={file.path}
            className={`flex items-center gap-2 px-3 py-1 rounded-t cursor-pointer text-sm ${
              file.path === activeFile
                ? 'bg-background border border-b-0'
                : 'hover:bg-background/50'
            }`}
            onClick={() => setActiveFile(file.path)}
          >
            <span>{file.path.split('/').pop()}</span>
            <button
              onClick={(e) => {
                e.stopPropagation();
                closeFile(file.path);
              }}
              className="hover:bg-accent rounded p-0.5"
            >
              <X className="h-3 w-3" />
            </button>
          </div>
        ))}
      </div>

      {/* Editor */}
      <div className="flex-1">
        {activeFileData && (
          <Editor
            height="100%"
            language={getLanguage(activeFileData.path)}
            value={activeFileData.content}
            onChange={handleEditorChange}
            theme="vs-dark"
            options={{
              minimap: { enabled: false },
              fontSize: 14,
              lineNumbers: 'on',
              scrollBeyondLastLine: false,
              automaticLayout: true,
            }}
          />
        )}
      </div>
    </div>
  );
}
