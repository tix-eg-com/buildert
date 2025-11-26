import { create } from 'zustand';
import type { EditorState } from '@/types';

export const useEditorStore = create<EditorState>((set) => ({
  openFiles: [],
  activeFile: null,

  openFile: (path: string, content: string) =>
    set((state) => {
      const exists = state.openFiles.find((f) => f.path === path);
      if (exists) {
        return { activeFile: path };
      }
      return {
        openFiles: [...state.openFiles, { path, content }],
        activeFile: path,
      };
    }),

  closeFile: (path: string) =>
    set((state) => ({
      openFiles: state.openFiles.filter((f) => f.path !== path),
      activeFile: state.activeFile === path ? null : state.activeFile,
    })),

  setActiveFile: (path: string) =>
    set({ activeFile: path }),

  updateFileContent: (path: string, content: string) =>
    set((state) => ({
      openFiles: state.openFiles.map((f) =>
        f.path === path ? { ...f, content } : f
      ),
    })),
}));
