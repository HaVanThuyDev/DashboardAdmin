import streamlit as st
import pandas as pd
import datetime
import time

# --- CẤU HÌNH TRANG ---
st.set_page_config(
    page_title="Hệ thống Quản lý Bi-a Pro",
    page_icon="🎱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- CSS TÙY CHỈNH ĐỂ GIAO DIỆN ĐẸP HƠN ---
st.markdown("""
<style>
    .metric-card {
        background-color: #f0f2f6;
        padding: 15px;
        border-radius: 10px;
        border-left: 5px solid #ff4b4b;
    }
    .stButton>button {
        width: 100%;
        border-radius: 5px;
    }
    .occupied {
        color: #ff4b4b;
        font-weight: bold;
    }
    .free {
        color: #00cc66;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

# --- KHỞI TẠO DỮ LIỆU (SESSION STATE) ---
if 'tables' not in st.session_state:
    # Khởi tạo 6 bàn
    st.session_state.tables = {
        i: {'status': 'Trống', 'start_time': None, 'order': []} 
        for i in range(1, 7)
    }

if 'revenue_history' not in st.session_state:
    st.session_state.revenue_history = []

# --- MENU ĐỒ UỐNG/ĐỒ ĂN ---
MENU_ITEMS = {
    "Nước Suối": 10000,
    "Sting / Redbull": 15000,
    "Cà phê đá": 20000,
    "Mì tôm trứng": 25000,
    "Thuốc lá": 30000
}

# --- SIDEBAR: CẤU HÌNH ---
with st.sidebar:
    st.title("🎱 Bi-a Manager")
    st.markdown("---")
    PRICE_PER_HOUR = st.number_input("Giá giờ chơi (VND/h)", value=60000, step=5000)
    st.markdown("---")
    st.subheader("Hướng dẫn")
    st.info("Nhấn 'Bắt đầu' để tính giờ. Nhấn 'Thêm món' để gọi đồ. Nhấn 'Thanh toán' để kết thúc và lưu doanh thu.")

# --- HÀM XỬ LÝ ---
def start_table(table_id):
    st.session_state.tables[table_id]['status'] = 'Đang chơi'
    st.session_state.tables[table_id]['start_time'] = datetime.datetime.now()

def stop_table(table_id, total_money):
    # Lưu vào lịch sử
    st.session_state.revenue_history.append({
        'time': datetime.datetime.now(),
        'table': f"Bàn {table_id}",
        'amount': total_money
    })
    # Reset bàn
    st.session_state.tables[table_id]['status'] = 'Trống'
    st.session_state.tables[table_id]['start_time'] = None
    st.session_state.tables[table_id]['order'] = []
    st.success(f"Đã thanh toán Bàn {table_id}: {total_money:,.0f} VND")
    st.rerun()

def add_order(table_id, item_name):
    st.session_state.tables[table_id]['order'].append({
        'item': item_name,
        'price': MENU_ITEMS[item_name]
    })

# --- GIAO DIỆN CHÍNH ---
st.title("🎱 Dashboard Quản Lý Câu Lạc Bộ Bi-a")

# 1. KPI Metrics (Chỉ số thời gian thực)
total_revenue = sum(item['amount'] for item in st.session_state.revenue_history)
active_tables = sum(1 for t in st.session_state.tables.values() if t['status'] == 'Đang chơi')
total_orders_today = len(st.session_state.revenue_history)

col1, col2, col3 = st.columns(3)
col1.metric("Doanh thu hôm nay", f"{total_revenue:,.0f} VND", "💰")
col2.metric("Bàn đang hoạt động", f"{active_tables} / 6", "🔥")
col3.metric("Lượt khách", f"{total_orders_today}", "👥")

st.markdown("---")

# 2. Lưới hiển thị trạng thái bàn (Table Grid)
st.subheader("Trạng thái bàn")

# Chia thành 2 hàng, mỗi hàng 3 bàn
for row in range(2):
    cols = st.columns(3)
    for i in range(3):
        table_id = row * 3 + i + 1
        table_data = st.session_state.tables[table_id]
        
        with cols[i]:
            with st.container(border=True):
                # Header của từng bàn
                status_color = "🔴" if table_data['status'] == 'Đang chơi' else "🟢"
                st.markdown(f"### {status_color} Bàn {table_id}")
                
                if table_data['status'] == 'Trống':
                    st.write("Trạng thái: **Sẵn sàng**")
                    if st.button(f"Bắt đầu chơi", key=f"start_{table_id}"):
                        start_table(table_id)
                        st.rerun()
                else:
                    # Logic tính tiền giờ
                    start_time = table_data['start_time']
                    now = datetime.datetime.now()
                    duration = now - start_time
                    minutes_played = duration.total_seconds() / 60
                    hours_played = minutes_played / 60
                    money_play = hours_played * PRICE_PER_HOUR
                    
                    # Logic tính tiền đồ uống
                    money_order = sum(item['price'] for item in table_data['order'])
                    total_money = money_play + money_order
                    
                    st.write(f"⏱️ Bắt đầu: {start_time.strftime('%H:%M')}")
                    st.write(f"⏳ Thời gian: **{int(minutes_played)} phút**")
                    st.write(f"💵 Tiền giờ: {money_play:,.0f} đ")
                    
                    # Hiển thị Order
                    if table_data['order']:
                        with st.expander(f"Đã gọi ({len(table_data['order'])})"):
                            for item in table_data['order']:
                                st.text(f"- {item['item']}: {item['price']:,} đ")
                        st.write(f"🥤 Tiền nước: {money_order:,.0f} đ")
                    
                    st.markdown(f"#### Tổng: {total_money:,.0f} VND")
                    
                    # Form gọi món
                    c1, c2 = st.columns([2, 1])
                    with c1:
                        selected_item = st.selectbox("Chọn món", list(MENU_ITEMS.keys()), key=f"sel_{table_id}", label_visibility="collapsed")
                    with c2:
                        if st.button("Thêm", key=f"add_{table_id}"):
                            add_order(table_id, selected_item)
                            st.rerun()
                            
                    # Nút thanh toán
                    if st.button("Thanh toán & Trả bàn", key=f"stop_{table_id}", type="primary"):
                        stop_table(table_id, total_money)

st.markdown("---")

# 3. Khu vực Báo cáo & Biểu đồ (Analytics)
st.subheader("📊 Báo cáo doanh thu")

if st.session_state.revenue_history:
    df = pd.DataFrame(st.session_state.revenue_history)
    
    # Bảng chi tiết
    with st.expander("Xem lịch sử chi tiết"):
        st.dataframe(df.style.format({"amount": "{:,.0f}"}))
    
    # Biểu đồ
    col_chart1, col_chart2 = st.columns(2)
    
    with col_chart1:
        st.caption("Doanh thu theo từng lượt chơi")
        st.bar_chart(df, x="time", y="amount")
        
    with col_chart2:
        # Tính tổng doanh thu đơn giản để demo (Trong thực tế có thể nhóm theo giờ)
        st.caption("Tổng quan đóng góp")
        st.line_chart(df["amount"])

else:
    st.info("Chưa có dữ liệu thanh toán trong phiên làm việc này.")