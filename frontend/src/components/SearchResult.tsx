import { useSearchStore } from "../stores/searchStore";

export default function SearchResult() {
  const { result, isSearching, query } = useSearchStore();

  if (isSearching) {
    return (
      <div className="space-y-4">
        <div className="rounded-xl bg-gray-50 border border-gray-200 p-5">
          <div className="flex items-start gap-3">
            <div className="mt-0.5 flex h-7 w-7 shrink-0 items-center justify-center rounded-full bg-blue-100 text-xs font-bold text-blue-600">
              AI
            </div>
            <div className="space-y-2 flex-1">
              <div className="h-4 w-3/4 animate-pulse rounded bg-gray-200" />
              <div className="h-4 w-1/2 animate-pulse rounded bg-gray-200" />
              <div className="h-4 w-2/3 animate-pulse rounded bg-gray-200" />
            </div>
          </div>
        </div>
        <p className="text-center text-xs text-gray-400">
          "{query}" 에 대해 LLM이 답변을 생성하고 있습니다...
        </p>
      </div>
    );
  }

  if (!result) return null;

  return (
    <div className="space-y-4">
      <div className="rounded-xl bg-gray-50 border border-gray-200 p-5">
        <div className="flex items-start gap-3">
          <div className="mt-0.5 flex h-7 w-7 shrink-0 items-center justify-center rounded-full bg-blue-100 text-xs font-bold text-blue-600">
            AI
          </div>
          <p className="text-sm leading-relaxed text-gray-800 whitespace-pre-line">
            {result.answer}
          </p>
        </div>
      </div>

      {result.items.length === 0 ? (
        <p className="text-center text-gray-400 py-8">
          검색 결과가 없습니다.
        </p>
      ) : (
        <div className="space-y-3">
          <h3 className="text-sm font-semibold text-gray-500">
            검색된 스터디 {result.items.length}건
          </h3>
          {result.items.map((item, idx) => (
            <div
              key={item.id}
              className="rounded-lg border border-gray-200 p-4 hover:shadow-md transition"
            >
              <div className="flex items-start justify-between">
                <div className="space-y-1">
                  <div className="flex items-center gap-2">
                    <span className="text-xs font-bold text-blue-600">
                      #{idx + 1}
                    </span>
                    <h3 className="font-semibold text-gray-900">
                      {item.title}
                    </h3>
                  </div>
                  <p className="text-sm text-gray-500 line-clamp-2">
                    {item.description}
                  </p>
                </div>
                <span className="shrink-0 ml-3 rounded-full bg-green-100 px-2.5 py-0.5 text-xs font-medium text-green-700">
                  {(item.score * 100).toFixed(1)}%
                </span>
              </div>
              <div className="mt-3 flex flex-wrap gap-2">
                <Tag label={item.category} />
                <Tag label={item.location} />
                <Tag label={item.meeting_time} />
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}

function Tag({ label }: { label: string }) {
  return (
    <span className="inline-block rounded-md bg-gray-100 px-2 py-0.5 text-xs text-gray-600">
      {label}
    </span>
  );
}
