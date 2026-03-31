import { useState } from "react";
import { useCreateStudy } from "../hooks/useStudies";

const CATEGORIES = [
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

const INITIAL = {
  title: "",
  description: "",
  category: "IT/개발",
  location: "",
  meeting_time: "",
  max_members: 5,
  is_open: true,
};

export default function CreateStudyForm({ onClose }: { onClose: () => void }) {
  const [form, setForm] = useState(INITIAL);
  const createMutation = useCreateStudy();

  const set = (key: string, value: string | number | boolean) =>
    setForm((prev) => ({ ...prev, [key]: value }));

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    createMutation.mutate(form, {
      onSuccess: () => {
        setForm(INITIAL);
        onClose();
      },
    });
  };

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center bg-black/40">
      <form
        onSubmit={handleSubmit}
        className="w-full max-w-lg rounded-xl bg-white p-6 shadow-xl space-y-4"
      >
        <div className="flex items-center justify-between">
          <h2 className="text-lg font-bold">스터디 만들기</h2>
          <button
            type="button"
            onClick={onClose}
            className="text-gray-400 hover:text-gray-600 text-xl leading-none"
          >
            &times;
          </button>
        </div>

        <input
          required
          placeholder="제목"
          value={form.title}
          onChange={(e) => set("title", e.target.value)}
          className="w-full rounded-lg border border-gray-300 px-3 py-2 text-sm outline-none focus:border-blue-500"
        />
        <textarea
          required
          placeholder="설명"
          rows={3}
          value={form.description}
          onChange={(e) => set("description", e.target.value)}
          className="w-full rounded-lg border border-gray-300 px-3 py-2 text-sm outline-none focus:border-blue-500 resize-none"
        />
        <div className="grid grid-cols-2 gap-3">
          <select
            value={form.category}
            onChange={(e) => set("category", e.target.value)}
            className="rounded-lg border border-gray-300 px-3 py-2 text-sm outline-none focus:border-blue-500"
          >
            {CATEGORIES.map((c) => (
              <option key={c}>{c}</option>
            ))}
          </select>
          <input
            required
            placeholder="장소"
            value={form.location}
            onChange={(e) => set("location", e.target.value)}
            className="rounded-lg border border-gray-300 px-3 py-2 text-sm outline-none focus:border-blue-500"
          />
          <input
            required
            placeholder="시간 (예: 토요일 15:00)"
            value={form.meeting_time}
            onChange={(e) => set("meeting_time", e.target.value)}
            className="rounded-lg border border-gray-300 px-3 py-2 text-sm outline-none focus:border-blue-500"
          />
          <input
            type="number"
            min={2}
            max={50}
            value={form.max_members}
            onChange={(e) => set("max_members", Number(e.target.value))}
            className="rounded-lg border border-gray-300 px-3 py-2 text-sm outline-none focus:border-blue-500"
          />
        </div>

        <button
          type="submit"
          disabled={createMutation.isPending}
          className="w-full rounded-lg bg-blue-600 py-2.5 text-sm font-medium text-white hover:bg-blue-700 disabled:opacity-50 transition"
        >
          {createMutation.isPending ? "생성 중..." : "생성하기"}
        </button>
      </form>
    </div>
  );
}
