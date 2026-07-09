import streamlit as set_app_config
import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path

# 1. Streamlit 페이지 기본 설정 (상단 탭 제목 및 아이콘)
st.set_page_config(
    page_title="틀린그림찾기 예측 게임",
    page_icon="🎮",
    layout="wide"
)

# 2. 타이틀 및 앱 소개 (한국어)
st.title("🎮 틀린그림찾기 예측 게임")
st.markdown("""
제한 시간 안에 틀린 그림을 찾고 결과를 예측하는 게임입니다. 
친구들과 함께 방을 만들고 경기 결과를 예측하여 최고 점수에 도전해보세요!
""")
st.write("---")

# 3. htmls/index.html 파일 경로 설정 (상대 경로)
current_dir = Path(__file__).resolve().parent
html_file_path = current_dir / "htmls" / "index.html"

# 4. 파일 존재 여부 확인 및 렌더링
if html_file_path.exists():
    try:
        # 파일 읽기 (인코딩 처리)
        with open(html_file_path, "r", encoding="utf-8") as f:
            html_content = f.read()
        
        # Streamlit 컴포넌트를 이용해 전체 화면에 HTML 렌더링 (높이는 필요에 따라 조절 가능)
        components.html(html_content, height=800, scrolling=True)
        
    except Exception as e:
        st.error(f"⚠️ HTML 파일을 읽는 중 오류가 발생했습니다: {e}")
else:
    # 5. 파일이 없을 때 보여줄 한국어 안내 메시지
    st.info("💡 **안내 메시지**")
    st.warning("`htmls/index.html` 파일을 찾을 수 없습니다.")
    st.markdown(f"""
    현재 지정된 경로에 게임 파일이 존재하지 않습니다.  
    프로젝트 폴더 구조가 올바르게 구성되어 있는지 확인해주세요.
    
    **정상적인 폴더 구조:**
    ```text
    내-웹앱/
    ├── app.py
    ├── requirements.txt
    └── htmls/
        └── index.html (이 파일이 필요합니다)
    ```
    """)
