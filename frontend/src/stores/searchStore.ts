import { create } from "zustand";
import type { StudySearchResponse } from "../types/study";

interface SearchState {
  query: string;
  result: StudySearchResponse | null;
  setQuery: (query: string) => void;
  setResult: (result: StudySearchResponse | null) => void;
  clear: () => void;
}

export const useSearchStore = create<SearchState>((set) => ({
  query: "",
  result: null,
  setQuery: (query) => set({ query }),
  setResult: (result) => set({ result }),
  clear: () => set({ query: "", result: null }),
}));
