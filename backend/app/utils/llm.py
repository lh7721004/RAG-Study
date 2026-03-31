from openai import OpenAI
from app.core.config import settings

client = OpenAI(
    base_url=settings.LLM_BASE_URL,
    api_key="lm-studio",
)


def generate_answer(query: str, context: str) -> str:
    response = client.chat.completions.create(
        model=settings.LLM_MODEL,
        messages=[
            {
                "role": "system",
                "content": (
                    "너는 대학생 스터디/모임 검색을 도와주는 친절한 어시스턴트야. "
                    "아래 검색 결과를 바탕으로 사용자의 질문에 자연스럽게 답변해줘. "
                    "검색 결과에 없는 내용은 지어내지 마. "
                    "답변은 한국어로, 3~5문장 이내로 간결하게 해줘."
                ),
            },
            {
                "role": "user",
                "content": f"질문: {query}\n\n검색 결과:\n{context}",
            },
        ],
        temperature=0.7,
        max_tokens=300,
    )
    return response.choices[0].message.content or ""
