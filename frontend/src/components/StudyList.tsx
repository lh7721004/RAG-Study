import { useStudies, useDeleteStudy, useUpdateOpenStatus } from "../hooks/useStudies";

export default function StudyList() {
  const { data: studies, isLoading, error } = useStudies();
  const deleteMutation = useDeleteStudy();
  const toggleMutation = useUpdateOpenStatus();

  if (isLoading) return <p className="text-center text-gray-400 py-8">불러오는 중...</p>;
  if (error) return <p className="text-center text-red-400 py-8">오류가 발생했습니다.</p>;
  if (!studies?.length) return <p className="text-center text-gray-400 py-8">등록된 스터디가 없습니다.</p>;

  return (
    <div className="space-y-2">
      <h2 className="text-lg font-bold text-gray-900">
        전체 스터디 <span className="text-sm font-normal text-gray-400">({studies.length}개)</span>
      </h2>
      <div className="overflow-hidden rounded-lg border border-gray-200">
        <table className="w-full text-sm">
          <thead className="bg-gray-50 text-left text-xs text-gray-500">
            <tr>
              <th className="px-4 py-3">제목</th>
              <th className="px-4 py-3">카테고리</th>
              <th className="px-4 py-3">장소</th>
              <th className="px-4 py-3">시간</th>
              <th className="px-4 py-3">상태</th>
              <th className="px-4 py-3"></th>
            </tr>
          </thead>
          <tbody className="divide-y divide-gray-100">
            {studies.slice(0, 50).map((study) => (
              <tr key={study.id} className="hover:bg-gray-50 transition">
                <td className="px-4 py-3 font-medium text-gray-900">{study.title}</td>
                <td className="px-4 py-3 text-gray-500">{study.category}</td>
                <td className="px-4 py-3 text-gray-500">{study.location}</td>
                <td className="px-4 py-3 text-gray-500">{study.meeting_time}</td>
                <td className="px-4 py-3">
                  <button
                    onClick={() => toggleMutation.mutate({ id: study.id, is_open: !study.is_open })}
                    className={`rounded-full px-2.5 py-0.5 text-xs font-medium transition ${
                      study.is_open
                        ? "bg-green-100 text-green-700 hover:bg-green-200"
                        : "bg-gray-100 text-gray-500 hover:bg-gray-200"
                    }`}
                  >
                    {study.is_open ? "모집중" : "마감"}
                  </button>
                </td>
                <td className="px-4 py-3">
                  <button
                    onClick={() => {
                      if (confirm("정말 삭제하시겠습니까?")) deleteMutation.mutate(study.id);
                    }}
                    className="text-xs text-red-400 hover:text-red-600 transition"
                  >
                    삭제
                  </button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
