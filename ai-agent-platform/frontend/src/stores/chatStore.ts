import { create } from 'zustand';
import type { ChatState, Message } from '@/types';

export const useChatStore = create<ChatState>((set) => ({
  messages: [],
  isLoading: false,

  addMessage: (message: Message) =>
    set((state) => ({
      messages: [...state.messages, message],
    })),

  setLoading: (loading: boolean) =>
    set({ isLoading: loading }),

  clearMessages: () =>
    set({ messages: [] }),
}));
