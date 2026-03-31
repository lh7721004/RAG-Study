import { create } from "zustand";
import type { StudySearchResponse } from "../types/study";

interface SearchState {
  query: string;
  result: StudySearchResponse | null;
  isSearching: boolean;
  setQuery: (query: string) => void;
  setResult: (result: StudySearchResponse | null) => void;
  setIsSearching: (v: boolean) => void;
  clear: () => void;
}

export const useSearchStore = create<SearchState>((set) => ({
  query: "",
  result: null,
  isSearching: false,
  setQuery: (query) => set({ query }),
  setResult: (result) => set({ result }),
  setIsSearching: (isSearching) => set({ isSearching }),
  clear: () => set({ query: "", result: null, isSearching: false }),
}));
