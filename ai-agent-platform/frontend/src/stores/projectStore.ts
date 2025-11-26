import { create } from 'zustand';
import type { ProjectState, Project } from '@/types';

export const useProjectStore = create<ProjectState>((set) => ({
  currentProject: null,
  projects: [],

  setCurrentProject: (project: Project | null) =>
    set({ currentProject: project }),

  setProjects: (projects: Project[]) =>
    set({ projects }),
}));
