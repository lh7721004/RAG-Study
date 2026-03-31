import { useSearchStore } from "../stores/searchStore";

export default function SearchResult() {
  const { result } = useSearchStore();

  if (!result) return null;

  return (
    <div className="space-y-4">
      <div className="rounded-lg bg-blue-50 p-4 text-sm text-blue-800">
        {result.answer}
      </div>

      {result.items.length === 0 ? (
        <p className="text-center text-gray-400 py-8">
          검색 결과가 없습니다.
        </p>
      ) : (
        <div className="space-y-3">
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
