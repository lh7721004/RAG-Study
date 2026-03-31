import { useState } from "react";
import { QueryClient, QueryClientProvider } from "@tanstack/react-query";
import SearchBar from "./components/SearchBar";
import SearchResult from "./components/SearchResult";
import StudyList from "./components/StudyList";
import CreateStudyForm from "./components/CreateStudyForm";

const queryClient = new QueryClient({
  defaultOptions: {
    queries: {
      staleTime: 1000 * 30,
      retry: 1,
    },
  },
});

function App() {
  const [showCreate, setShowCreate] = useState(false);
  const [tab, setTab] = useState<"search" | "list">("search");

  return (
    <QueryClientProvider client={queryClient}>
      <div className="min-h-screen bg-gray-50">
        <header className="border-b border-gray-200 bg-white">
          <div className="mx-auto flex max-w-4xl items-center justify-between px-6 py-4">
            <h1 className="text-xl font-bold text-gray-900">
              Study RAG
            </h1>
            <button
              onClick={() => setShowCreate(true)}
              className="rounded-lg bg-blue-600 px-4 py-2 text-sm font-medium text-white hover:bg-blue-700 transition"
            >
              + 스터디 만들기
            </button>
          </div>
        </header>

        <main className="mx-auto max-w-4xl px-6 py-6 space-y-6">
          <div className="flex gap-1 rounded-lg bg-gray-100 p-1">
            <TabButton
              active={tab === "search"}
              onClick={() => setTab("search")}
            >
              RAG 검색
            </TabButton>
            <TabButton
              active={tab === "list"}
              onClick={() => setTab("list")}
            >
              전체 목록
            </TabButton>
          </div>

          {tab === "search" ? (
            <div className="space-y-6">
              <SearchBar />
              <SearchResult />
            </div>
          ) : (
            <StudyList />
          )}
        </main>

        {showCreate && <CreateStudyForm onClose={() => setShowCreate(false)} />}
      </div>
    </QueryClientProvider>
  );
}

function TabButton({
  active,
  onClick,
  children,
}: {
  active: boolean;
  onClick: () => void;
  children: React.ReactNode;
}) {
  return (
    <button
      onClick={onClick}
      className={`flex-1 rounded-md px-4 py-2 text-sm font-medium transition ${
        active
          ? "bg-white text-gray-900 shadow-sm"
          : "text-gray-500 hover:text-gray-700"
      }`}
    >
      {children}
    </button>
  );
}

export default App;
