import random
from app.db.mysql import SessionLocal
from app.dto.study.command_dto import StudyCreateRequest
from app.services.study.command_service import create_study

# 1. 카테고리별 활동 시간 가중치 설정 (Real-world 로직)
# (시작시간 하한, 시작시간 상한, 권장 인원)
category_configs = {
    "IT/개발": {"times": (10, 26), "members": (2, 8)},      # 오전 10시 ~ 새벽 2시
    "어학/자격증": {"times": (9, 21), "members": (3, 10)},    # 오전 9시 ~ 저녁 9시
    "운동/액티비티": {"times": (6, 22), "members": (2, 25)},  # 새벽 6시 ~ 밤 10시
    "취미/친목": {"times": (12, 28), "members": (3, 15)},     # 낮 12시 ~ 새벽 4시 (술자리 포함)
    "문화/예술": {"times": (10, 20), "members": (2, 10)},     # 낮 시간 위주
    "경제/비즈니스": {"times": (8, 22), "members": (3, 12)},   # 장 열리는 시간 ~ 저녁
    "취업/커리어": {"times": (10, 21), "members": (2, 6)},    # 일과 시간
    "생활/기타": {"times": (5, 24), "members": (2, 20)},      # 24시간 무관
    "대학생활": {"times": (9, 23), "members": (2, 10)}       # 수업 시간 및 방과 후
}

categories_map = {
    "IT/개발": ["FastAPI 백엔드", "React 프로젝트", "코테 1일 1문제", "딥러닝 논문", "해커톤 팀빌딩"],
    "어학/자격증": ["토익 스피킹", "JLPT 실전회화", "HSK 6급", "컴활 1급 실기", "정처기 필기"],
    "운동/액티비티": ["새벽 조깅", "배드민턴 번개", "풋살 매칭", "보문단지 라이딩", "야간 산행"],
    "취미/친목": ["보드게임 정모", "성건동 맛집 탐방", "심야 영화", "위스키 시음", "불금 술번개"],
    "문화/예술": ["필카 출사", "아이패드 드로잉", "전시회 관람", "통기타 연습", "가죽 공예"],
    "경제/비즈니스": ["주식 차트 공부", "부동산 경매", "뉴스레터 구독", "창업 기획", "코인 투자"],
    "취업/커리어": ["자소서 첨삭", "모의 면접", "NCS 풀이", "직무 멘토링", "포트폴리오 리뷰"],
    "생활/기타": ["미라클 모닝", "반찬 나눔", "댕댕이 산책", "자취방 대청소", "중고거래 동행"],
    "대학생활": ["캡스톤 팀플", "중간고사 족보", "학식 메이트", "공강 보드게임", "도서관 자리맡기"]
}

locations = [
    "원효관 4층", "공학관 세미나실", "중앙도서관 옥상", "학생회관 동아리방",
    "운동장 트랙", "성건동 편의점 앞", "석장동 카페", "황리단길 입구",
    "보문호수", "경주역", "디스코드", "ZOOM", "카톡 오픈채팅", "백상관"
]

def format_time(hour):
    """24시간제를 넘어서는 시간(새벽)을 사람이 읽기 편하게 변환"""
    actual_hour = hour % 24
    return f"{actual_hour:02d}:00"

def generate_time_focused_data(count=1500):
    dummy_data = []
    cat_keys = list(categories_map.keys())
    
    for i in range(1, count + 1):
        main_cat = random.choice(cat_keys)
        sub_topic = random.choice(categories_map[main_cat])
        config = category_configs[main_cat]
        
        # 시간 생성 (카테고리별 특성 반영)
        start_h = random.randint(config["times"][0], config["times"][1])
        time_str = format_time(start_h)
        day = random.choice(["월", "화", "수", "목", "금", "토", "일"])
        
        title = f"[{day}요일 {time_str}] {sub_topic} ({i})"
        
        description = (
            f"분류: {main_cat}. {sub_topic} 하실 분 모집합니다. "
            f"일시: {day}요일 {time_str}부터 시작. "
            f"장소: {random.choice(locations)}. "
            f"인원 차면 마감하니 편하게 연락주세요."
        )
        
        request = StudyCreateRequest(
            title=title,
            description=description,
            category=main_cat,
            location=random.choice(locations),
            meeting_time=f"{day}요일 {time_str}",
            max_members=random.randint(config["members"][0], config["members"][1]),
            is_open=True,
        )
        dummy_data.append(request)
    return dummy_data

def main():
    db = SessionLocal()
    total_count = 1500 # 데이터 양 대폭 증량
    all_data = generate_time_focused_data(total_count)
    
    print(f"작업 시작: 총 {total_count}개 모임 데이터 생성 및 삽입")
    
    success = 0
    try:
        for idx, item in enumerate(all_data):
            try:
                create_study(db, item)
                success += 1
                if success % 100 == 0:
                    print(f"진행: {success}/{total_count} (현재: {item.title})")
            except Exception as e:
                print(f"실패 ({idx}번): {e}")
                db.rollback()
        
        db.commit()
        print(f"완료: 총 {success}개의 데이터가 DB에 반영되었습니다.")
    finally:
        db.close()

if __name__ == "__main__":
    main()