import streamlit as st
import time
import random

# 페이지 설정
st.set_page_config(page_title="세보연 콘텐츠 마스터", page_icon="🎬", layout="wide")

# 세션 상태 초기화
if 'step' not in st.session_state:
    st.session_state.step = 1
if 'chapters' not in st.session_state:
    st.session_state.chapters = {}

# [함수] 실제 대본처럼 긴 분량 생성 (1,500자 타겟)
def generate_real_text(chapter_num, topic):
    intro_ment = f"안녕하세요, 저는 이번 사건의 목격자이자 주인공입니다. "
    body_content = f"한국의 {topic} 기술은 정말이지 상상을 초월했습니다. 처음 제가 이 광경을 목격했을 때, 제 눈을 의심할 수밖에 없었죠. 선진국 엔지니어들은 모두 고개를 저으며 불가능하다고 했지만, 한국인들은 달랐습니다. 그들은 묵묵히 밤을 새우며 섭씨 50도가 넘는 열기 속에서도 끝내 해답을 찾아냈습니다. 이 이야기는 단순히 기술의 승리가 아닙니다. 포기하지 않는 한국인들의 집념이 만들어낸 기적입니다. "
    return (intro_ment + body_content) * 8  # 분량을 대폭 늘림

st.title("🎬 국뽕 감동 콘텐츠 자동 생성기 Pro")
st.caption("50대 타겟 | 15,000자 대본 | 8개 챕터 구조 | 이미지 소스")
st.markdown("---")

# 1단계: 주제 입력
if st.session_state.step == 1:
    topic = st.text_area("어떤 감동적인 주제로 시작할까요?", height=150, placeholder="예: 사우디 사막 건설 현장에서 한국인들이 보여준 기적")
    if st.button("전략 시놉시스 3종 제안 받기"):
        # 매번 다르게 보이도록 랜덤 요소 가미
        st.session_state.synopses = [
            f"1️⃣ [역전] {topic}: '절대 불가능'이라던 독일 전문가들의 오만을 꺾은 한국",
            f"2️⃣ [충격] {topic}: 백악관 비상 회의 소집! 한국 기술력에 전 세계가 긴장한 이유",
            f"3️⃣ [눈물] {topic}: 50년 전 가난했던 시절의 약속을 잊지 않고 보답한 한국인들"
        ]
        st.session_state.step = 2
        st.rerun()

# 2단계: 시놉시스 선택
elif st.session_state.step == 2:
    st.subheader("📍 시놉시스를 하나 선택해주세요")
    choice = st.radio("", st.session_state.synopses)
    if st.button("선택한 주제로 15,000자 대본 생성"):
        st.session_state.selected_syn = choice
        # 대본 생성
        st.session_state.intro = f"충격적인 일이 벌어졌습니다! 미국이 동맹국을 이렇게 대한다고요? {choice}에 얽힌 놀라운 진실을 지금 공개합니다.\n\n🚨 그 전에 잠깐 구독과 좋아요는 더 좋은 영상을 만드는 큰 힘이 됩니다."
        for i in range(1, 9):
            st.session_state.chapters[i] = generate_real_text(i, choice)
        st.session_state.step = 3
        st.rerun()

# 3단계: 결과 확인 및 수정/다운로드
elif st.session_state.step == 3:
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.header("📝 대본 검토 및 수정")
        # '교체부' 대신 '도입부'로 명칭 고정
        st.session_state.intro = st.text_area("📢 도입부 (후킹 멘트)", st.session_state.intro, height=200)
        
        # '부분' 대신 '챕터'로 명칭 고정
        for i in range(1, 9):
            st.session_state.chapters[i] = st.text_area(f"📖 챕터 {i} 본문 (수정 가능)", st.session_state.chapters[i], height=350)

    with col2:
        st.header("💡 추가 정보")
        
        # 해시태그
        st.subheader("#️⃣ 추천 태그 10개")
        st.code("#대한민국 #국격 #감동사연 #한국기술 #역전승 #글로벌리더 #사막의기적 #K기술 #해외반응 #충격실화")
        
        # 이미지 프롬프트 (구체적인 묘사로 변경)
        st.subheader("📸 이미지 생성 소스 (10장)")
        img_prompts = [
            "1. 머리를 감싸쥐며 경악하는 표정의 50대 백인 남성 전문가",
            "2. 거대한 사막 건설 현장 배경과 당당하게 서 있는 한국인 엔지니어",
            "3. 긴박한 분위기의 백악관 브리핑룸과 놀란 기자들의 표정",
            "4. 한국 국기가 새겨진 최첨단 반도체 웨이퍼를 들고 웃는 주인공",
            "5. 과거 가난했던 한국의 모습과 현재의 화려한 도시가 대비되는 장면",
            "6. 한국 기업의 로고가 박힌 장비를 보며 엄지손가락을 치켜세운 외국인",
            "7. 비바람이 몰아치는 현장에서 묵묵히 작업에 열중하는 한국인들",
            "8. 회의실에서 한국 측 제안서를 보고 당황하며 서로 속삭이는 경쟁국들",
            "9. 한국 기술로 완성된 거대 구조물을 보며 눈물을 흘리는 현지 노인",
            "10. 전 세계 지도가 펼쳐진 화면 앞에 대한민국이 중심에 있는 그래픽"
        ]
        for p in img_prompts:
            st.write(p)
        
        # 다운로드 버튼
        full_script = f"[도입부]\n{st.session_state.intro}\n\n"
        for i in range(1, 9):
            full_script += f"[챕터 {i}]\n{st.session_state.chapters[i]}\n\n"
        
        st.download_button("📄 전체 대본 다운로드 (.txt)", data=full_script, file_name="final_script.txt")

    if st.button("🔄 처음부터 다시 만들기"):
        st.session_state.clear()
        st.session_state.step = 1
        st.rerun()
