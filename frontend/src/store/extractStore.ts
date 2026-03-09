import { create } from 'zustand';

type ExtractState = {
  content: string;
  setContent: (c: string) => void;
};

export const useExtractStore = create<ExtractState>((set) => ({
  content: '',
  setContent: (c) => set({ content: c }),
}));
