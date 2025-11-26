'use client';

import React, { useState, useEffect } from 'react';
import { ChevronRight, ChevronDown, File, Folder } from 'lucide-react';
import type { FileNode } from '@/types';
import { filesApi } from '@/lib/api';
import { useEditorStore } from '@/stores/editorStore';
import { getFileIcon } from '@/lib/utils';

interface FileTreeProps {
  projectId: string;
}

interface TreeNodeProps {
  node: FileNode;
  level: number;
  onFileClick: (path: string) => void;
}

function TreeNode({ node, level, onFileClick }: TreeNodeProps) {
  const [isOpen, setIsOpen] = useState(level === 0);

  if (node.type === 'file') {
    return (
      <div
        className="flex items-center gap-2 px-2 py-1 hover:bg-accent cursor-pointer rounded text-sm"
        style={{ paddingLeft: `${level * 16 + 8}px` }}
        onClick={() => onFileClick(node.path!)}
      >
        <span>{getFileIcon(node.name)}</span>
        <span>{node.name}</span>
      </div>
    );
  }

  return (
    <div>
      <div
        className="flex items-center gap-2 px-2 py-1 hover:bg-accent cursor-pointer rounded text-sm"
        style={{ paddingLeft: `${level * 16 + 8}px` }}
        onClick={() => setIsOpen(!isOpen)}
      >
        {isOpen ? (
          <ChevronDown className="h-4 w-4" />
        ) : (
          <ChevronRight className="h-4 w-4" />
        )}
        <Folder className="h-4 w-4" />
        <span>{node.name}</span>
      </div>
      {isOpen && node.children && (
        <div>
          {node.children.map((child, idx) => (
            <TreeNode
              key={idx}
              node={child}
              level={level + 1}
              onFileClick={onFileClick}
            />
          ))}
        </div>
      )}
    </div>
  );
}

export default function FileTree({ projectId }: FileTreeProps) {
  const [tree, setTree] = useState<FileNode | null>(null);
  const [loading, setLoading] = useState(true);
  const { openFile } = useEditorStore();

  useEffect(() => {
    loadFileTree();
  }, [projectId]);

  const loadFileTree = async () => {
    try {
      setLoading(true);
      const data = await filesApi.getTree(projectId);
      setTree(data);
    } catch (error) {
      console.error('Failed to load file tree:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleFileClick = async (path: string) => {
    try {
      const fileData = await filesApi.read(projectId, path);
      openFile(path, fileData.content);
    } catch (error) {
      console.error('Failed to read file:', error);
    }
  };

  if (loading) {
    return (
      <div className="flex items-center justify-center h-full">
        <div className="text-sm text-muted-foreground">Loading files...</div>
      </div>
    );
  }

  if (!tree) {
    return (
      <div className="flex items-center justify-center h-full">
        <div className="text-sm text-muted-foreground">No files yet</div>
      </div>
    );
  }

  return (
    <div className="h-full overflow-y-auto p-2">
      <TreeNode node={tree} level={0} onFileClick={handleFileClick} />
    </div>
  );
}
