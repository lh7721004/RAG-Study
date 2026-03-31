import { useState } from "react";
import { useSearchStudies } from "../hooks/useStudies";
import { useSearchStore } from "../stores/searchStore";

const CATEGORIES = [
  "전체",
  "IT/개발",
  "어학/자격증",
  "운동/액티비티",
  "취미/친목",
  "문화/예술",
  "경제/비즈니스",
  "취업/커리어",
  "생활/기타",
  "대학생활",
];

export default function SearchBar() {
  const [input, setInput] = useState("");
  const [category, setCategory] = useState("전체");
  const { setQuery, setResult, setIsSearching } = useSearchStore();
  const search = useSearchStudies();

  const handleSearch = () => {
    const trimmed = input.trim();
    if (!trimmed) return;

    setQuery(trimmed);
    setResult(null);
    setIsSearching(true);
    search.mutate(
      {
        query: trimmed,
        top_k: 5,
        category: category === "전체" ? undefined : category,
      },
      {
        onSuccess: (data) => setResult(data),
        onSettled: () => setIsSearching(false),
      }
    );
  };

  return (
    <div className="space-y-3">
      <div className="flex gap-2">
        <input
          type="text"
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={(e) => e.key === "Enter" && handleSearch()}
          placeholder="자연어로 스터디를 검색해보세요 (예: 주말에 AI 공부하고 싶어)"
          className="flex-1 rounded-lg border border-gray-300 px-4 py-3 text-sm focus:border-blue-500 focus:ring-2 focus:ring-blue-200 outline-none transition"
        />
        <button
          onClick={handleSearch}
          disabled={search.isPending}
          className="rounded-lg bg-blue-600 px-6 py-3 text-sm font-medium text-white hover:bg-blue-700 disabled:opacity-50 transition"
        >
          {search.isPending ? "검색 중..." : "검색"}
        </button>
      </div>
      <div className="flex flex-wrap gap-2">
        {CATEGORIES.map((cat) => (
          <button
            key={cat}
            onClick={() => setCategory(cat)}
            className={`rounded-full px-3 py-1 text-xs font-medium transition ${
              category === cat
                ? "bg-blue-600 text-white"
                : "bg-gray-100 text-gray-600 hover:bg-gray-200"
            }`}
          >
            {cat}
          </button>
        ))}
      </div>
    </div>
  );
}
