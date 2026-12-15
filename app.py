import streamlit as st
import pandas as pd

# 1. Cấu hình trang rộng (Wide mode)
st.set_page_config(
    page_title="BookLoop | 校園二手書智慧交易與檢索系統",
    page_icon="📘",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Khởi tạo danh sách sách đã lưu (tạo tính năng hoàn thiện hơn)
if "saved_books" not in st.session_state:
    st.session_state.saved_books = []

# 2. CSS Tùy chỉnh: Tông sáng, thanh lịch, bố cục thẻ hiện đại
st.markdown("""
<style>
    /* Nền tổng thể sáng nhẹ */
    .stApp {
        background-color: #F8FAFC;
        color: #1E293B;
    }

    /* Sidebar sáng sạch */
    section[data-testid="stSidebar"] {
        background-color: #FFFFFF;
        border-right: 1px solid #E2E8F0;
    }

    /* Header Top Bar */
    .top-header {
        background: linear-gradient(90deg, #EFF6FF 0%, #F0F9FF 50%, #FEFCE8 100%);
        border: 1px solid #DBEAFE;
        border-radius: 16px;
        padding: 20px 26px;
        margin-bottom: 18px;
        display: flex;
        justify-content: space-between;
        align-items: center;
    }
    .top-header h2 {
        margin: 0;
        color: #1E3A8A;
        font-size: 1.65rem;
        font-weight: 800;
    }
    .top-header p {
        margin: 4px 0 0 0;
        color: #475569;
        font-size: 0.95rem;
    }

    /* Thẻ thống kê nhỏ gọn */
    .stat-box {
        background: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 12px;
        padding: 14px 16px;
        text-align: center;
        box-shadow: 0 2px 6px rgba(15, 23, 42, 0.02);
    }
    .stat-num {
        font-size: 1.5rem;
        font-weight: 800;
        color: #2563EB;
    }
    .stat-title {
        font-size: 0.85rem;
        color: #64748B;
        font-weight: 600;
    }

    /* Thẻ sách dạng Grid */
    .book-tile {
        background: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 14px;
        padding: 16px;
        height: 100%;
        box-shadow: 0 2px 8px rgba(15, 23, 42, 0.03);
        transition: all 0.2s ease;
    }
    .book-tile:hover {
        border-color: #93C5FD;
        transform: translateY(-3px);
        box-shadow: 0 8px 20px rgba(37, 99, 235, 0.08);
    }
    .tag-dept {
        background: #EFF6FF;
        color: #1D4ED8;
        padding: 3px 10px;
        border-radius: 20px;
        font-size: 0.75rem;
        font-weight: 700;
    }
    .tag-cond {
        background: #FEF9C3;
        color: #A16207;
        padding: 3px 10px;
        border-radius: 20px;
        font-size: 0.75rem;
        font-weight: 700;
        margin-left: 4px;
    }
    .price-tag {
        font-size: 1.2rem;
        font-weight: 800;
        color: #059669;
        margin-top: 10px;
    }
</style>
""", unsafe_allow_html=True)

# Dữ liệu mẫu (Thay bằng dữ liệu CSV/SQL của bạn)
sample_books = [
    {"id": 1, "title": "Introduction to Algorithms (4th Ed.)", "dept": "資訊工程學系", "course": "演算法", "cond": "九成新", "price": 650, "match": "98%"},
    {"id": 2, "title": "Database System Concepts (7th Ed.)", "dept": "資訊工程學系", "course": "資料庫系統", "cond": "八成新", "price": 520, "match": "95%"},
    {"id": 3, "title": "Linear Algebra and Its Applications", "dept": "資訊工程學系", "course": "線性代數", "cond": "九成新", "price": 450, "match": "92%"},
    {"id": 4, "title": "C++ Primer (5th Edition)", "dept": "資訊工程學系", "course": "程式設計", "cond": "近全新", "price": 580, "match": "90%"},
    {"id": 5, "title": "Artificial Intelligence: A Modern Approach", "dept": "資訊工程學系", "course": "人工智慧導論", "cond": "八五成新", "price": 700, "match": "96%"},
    {"id": 6, "title": "離散數學及其應用 (Discrete Mathematics)", "dept": "資訊工程學系", "course": "離散數學", "cond": "七成新", "price": 320, "match": "88%"},
]

# 3. SIDEBAR ĐIỀU HƯỚNG CHÍNH (Thay thế cho thanh Tab ngang cũ)
with st.sidebar:
    st.markdown("### 📘 BookLoop 導覽選單")
    menu = st.radio(
        "選擇功能模組：",
        [
            "✨ AI 智慧選書推薦",
            "🔍 索引關鍵字檢索",
            "🗂️ 資料庫篩選與統計",
            "⚡ 演算法效能實驗",
            f"❤️ 我的收藏清單 ({len(st.session_state.saved_books)})"
        ],
        label_visibility="collapsed"
    )

    st.divider()
    st.markdown("#### 🎛️ 全站快速篩選")
    selected_dept = st.selectbox("系所分類", ["全部系所", "資訊工程學系", "商管學院", "外語學院"])
    price_range = st.slider("預算範圍 (NT$)", 100, 1500, (100, 1000), step=50)
    st.caption("💡 提示：切換左側選單可體驗不同資料結構與演算法模組。")

# 4. TOP HEADER & METRICS
st.markdown("""
<div class="top-header">
    <div>
        <h2>📘 BookLoop 校園二手書循環平台</h2>
        <p>結合 AI 推薦代理、倒排索引檢索、SQL 條件查詢與二分搜尋效能分析</p>
    </div>
</div>
""", unsafe_allow_html=True)

m1, m2, m3, m4 = st.columns(4)
stats = [
    (m1, "111 本", "架上流通書籍"),
    (m2, "12 個", "涵蓋系所領域"),
    (m3, "省 50%", "平均購書折扣"),
    (m4, f"{len(st.session_state.saved_books)} 本", "已加入收藏清單"),
]
for col, num, title in stats:
    with col:
        st.markdown(f"""
        <div class="stat-box">
            <div class="stat-num">{num}</div>
            <div class="stat-title">{title}</div>
        </div>
        """, unsafe_allow_html=True)

st.write("")

# 5. NỘI DUNG TỪNG MỤC THEO MENU SIDEBAR
if menu == "✨ AI 智慧選書推薦":
    st.subheader("✨ 為你量身推薦的課程用書")
    user_goal = st.text_input("告訴 AI 你這學期修什麼課，或你的學習目標：", placeholder="例如：我想找資料結構與演算法相關的英文原版書...")

    # Hiển thị dạng lưới 3 cột (khác hẳn danh sách dọc)
    cols = st.columns(3)
    for idx, book in enumerate(sample_books):
        with cols[idx % 3]:
            st.markdown(f"""
            <div class="book-tile">
                <div>
                    <span class="tag-dept">{book['dept']}</span>
                    <span class="tag-cond">{book['cond']}</span>
                </div>
                <h4 style="margin: 10px 0 4px 0; color: #0F172A;">{book['title']}</h4>
                <div style="font-size: 0.85rem; color: #64748B;">適用課程：{book['course']} ｜ 推薦度 <b>{book['match']}</b></div>
                <div class="price-tag">NT$ {book['price']}</div>
            </div>
            """, unsafe_allow_html=True)
            if st.button("❤️ 收藏此書", key=f"save_{book['id']}", use_container_width=True):
                if book not in st.session_state.saved_books:
                    st.session_state.saved_books.append(book)
                    st.rerun()

elif menu == "🔍 索引關鍵字檢索":
    st.subheader("🔍 倒排索引 (Inverted Index) 快速檢索")
    kw = st.text_input("輸入書名或課程關鍵字：", placeholder="輸入 Algorithms, Database, 線性代數...")
    filtered = [
        b for b in sample_books
        if (kw.lower() in b["title"].lower() or kw in b["course"])
        and price_range[0] <= b["price"] <= price_range[1]
    ]
    st.write(f"共檢索到 **{len(filtered)}** 筆符合條件的結果：")
    st.dataframe(pd.DataFrame(filtered), use_container_width=True, hide_index=True)

elif menu == "🗂️ 資料庫篩選與統計":
    st.subheader("🗂️ 資料庫多條件查詢與價格分佈")
    df = pd.DataFrame(sample_books)
    c_left, c_right = st.columns([2, 1])
    with c_left:
        st.markdown("**書籍資料明細表**")
        st.dataframe(df, use_container_width=True, hide_index=True)
    with c_right:
        st.markdown("**各課程書籍價格對比**")
        st.bar_chart(df.set_index("course")["price"], color="#3B82F6")

elif menu == "⚡ 演算法效能實驗":
    st.subheader("⚡ 線性搜尋 vs 二分搜尋 效能基準測試")
    n_size = st.select_slider("選擇測試資料筆數 (N)：", options=[1000, 10000, 50000, 100000, 500000], value=50000)
    col_a, col_b = st.columns(2)
    col_a.metric("線性搜尋 O(n) 預估比較次數", f"{n_size // 2:,} 次", delta="隨資料量線性增加", delta_color="inverse")
    col_b.metric("二分搜尋 O(log n) 最多比較次數", f"{n_size.bit_length()} 次", delta="極速對數級別")
    st.info("👉 你可以將原本專案中的 `time.perf_counter()` 實測折線圖直接放在這個區塊。")

elif menu.startswith("❤️ 我的收藏清單"):
    st.subheader("❤️ 我的收藏與比價清單")
    if not st.session_state.saved_books:
        st.info("目前還沒有收藏任何書籍，請到「✨ AI 智慧選書推薦」點擊收藏按鈕！")
    else:
        total = sum(b["price"] for b in st.session_state.saved_books)
        st.success(f"已收藏 **{len(st.session_state.saved_books)}** 本書，預估總金額：**NT$ {total}**")
        st.dataframe(pd.DataFrame(st.session_state.saved_books), use_container_width=True, hide_index=True)
        if st.button("🗑️ 清空收藏清單"):
            st.session_state.saved_books = []
            st.rerun()