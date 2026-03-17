from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# 프론트엔드 통신 허용
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

DATABASE = {
    "ko": {
        "date": "2024년 5월 20일 월요일",
        "medHeader": "오늘의 약",
        "medications": [
            {"name": "리시노프릴", "use": "혈압 조절", "time": "아침 식사 후 1알"},
            {"name": "메트포르민", "use": "당뇨/혈당 조절", "time": "저녁 식사 후 1알"}
        ],
        "tips": ["싱겁게 드시는 것이 좋습니다", "식사 후 10분만 제자리 걸음을 하세요"]
    },
    "en": {
        "date": "Monday, May 20, 2024",
        "medHeader": "Today's Meds",
        "medications": [
            {"name": "Lisinopril", "use": "For High Blood Pressure", "time": "1 pill after breakfast"},
            {"name": "Metformin", "use": "For Diabetes/Blood Sugar", "time": "1 pill after dinner"}
        ],
        "tips": ["Eating low-salt food is better", "Walk in place for 10 min after meals"]
    }
}

# 1. 데이터를 주는 통로
@app.get("/get-data/{lang}")
async def get_data(lang: str):
    return DATABASE.get(lang, DATABASE["ko"])

# 2. 브라우저 접속 시 화면을 바로 보여주는 통로 (중요!)
@app.get("/", response_class=HTMLResponse)
async def read_root():
    return """
    <!DOCTYPE html>
    <html lang="ko">
    <head>
        <meta charset="UTF-8">
        <title>Silver Care - Medication Guide</title>
        <style>
            :root { --bg-color: #abc1d1; --kakao-yellow: #fee500; --text-brown: #3c1e1e; }
            body { background-color: var(--bg-color); font-family: 'Malgun Gothic', sans-serif; margin: 0; padding: 20px; display: flex; flex-direction: column; align-items: center; }
            .lang-bar { width: 100%; max-width: 400px; display: flex; justify-content: flex-end; gap: 10px; margin-bottom: 20px; }
            button { border: none; padding: 8px 16px; border-radius: 20px; cursor: pointer; font-weight: bold; background: white; }
            button.active { background-color: var(--kakao-yellow); border: 1px solid #e0c500; }
            .container { width: 100%; max-width: 400px; display: flex; flex-direction: column; gap: 15px; }
            .date-tag { background: rgba(0,0,0,0.2); color: white; padding: 5px 15px; border-radius: 15px; font-size: 0.8em; align-self: center; }
            .bubble { background: white; padding: 15px; border-radius: 15px; color: var(--text-brown); box-shadow: 2px 2px 5px rgba(0,0,0,0.1); }
            .bubble h2 { margin: 0 0 10px 0; font-size: 1.1em; color: #d32f2f; border-bottom: 1px solid #eee; padding-bottom: 5px; }
            .med-item { margin-bottom: 10px; }
            .tip-box { background-color: #fef01b; font-weight: bold; }
            ul { margin: 5px 0; padding-left: 20px; }
        </style>
    </head>
    <body>
        <div class="lang-bar">
            <button id="btn-ko" class="active" onclick="fetchData('ko')">한국어</button>
            <button id="btn-en" onclick="fetchData('en')">English</button>
        </div>
        <div class="container">
            <div id="date" class="date-tag">로딩 중...</div>
            <div class="bubble">
                <h2 id="medHeader">오늘의 약</h2>
                <div id="med-list"></div>
            </div>
            <div class="bubble tip-box">
                <span>💡 건강 관리 팁</span>
                <ul id="tip-list"></ul>
            </div>
        </div>
        <script>
            async function fetchData(lang) {
                document.querySelectorAll('button').forEach(btn => btn.classList.remove('active'));
                event.target.classList.add('active');
                try {
                    const response = await fetch(`/get-data/${lang}`);
                    const data = await response.json();
                    document.getElementById('date').innerText = data.date;
                    document.getElementById('medHeader').innerText = data.medHeader;
                    let medHtml = '';
                    data.medications.forEach(m => {
                        medHtml += `<div class="med-item"><strong>${m.name}</strong> (${m.use})<br>➔ ${m.time}</div>`;
                    });
                    document.getElementById('med-list').innerHTML = medHtml;
                    let tipHtml = '';
                    data.tips.forEach(t => { tipHtml += `<li>${t}</li>`; });
                    document.getElementById('tip-list').innerHTML = tipHtml;
                } catch (e) { alert("서버 통신 실패!"); }
            }
            window.onload = () => fetchData('ko');
        </script>
    </body>
    </html>
    """
