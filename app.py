import streamlit as st
import pandas as pd
import plotly.graph_objects as go

# ตั้งค่าหน้าเว็บให้รองรับทุกหน้าจอ (Responsive)
st.set_page_config(
    page_title="Influenza Forecast Thailand",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- CSS: ตกแต่งพื้นหลังไวรัส และ วงกลมพยากรณ์ 3D ---
st.markdown("""
    <style>
    /* พื้นหลังโทนน้ำเงินเข้มและตัวเชื้อไวรัส */
    .stApp {
        background-color: #050a18;
        background-image: 
            radial-gradient(circle at 10% 10%, rgba(0, 150, 255, 0.1) 0%, transparent 15%),
            radial-gradient(circle at 90% 20%, rgba(0, 100, 255, 0.08) 0%, transparent 20%),
            /* ตัวแทนเชื้อไวรัสแบบสุ่ม */
            url('https://www.transparentpng.com/download/virus/blue-virus-microbes-free-png-O9O9xS.png'),
            url('https://www.transparentpng.com/download/virus/blue-virus-microbes-free-png-O9O9xS.png'),
            url('https://www.transparentpng.com/download/virus/blue-virus-microbes-free-png-O9O9xS.png');
        background-repeat: no-repeat;
        background-position: 5% 15%, 85% 75%, 30% 85%;
        background-size: 150px, 100px, 80px;
        background-attachment: fixed;
    }

    /* วงกลม 3D ใสๆ ล้อมรอบตัวเลขพยากรณ์ */
    .glass-circle {
        background: rgba(255, 255, 255, 0.05);
        border: 2px solid rgba(255, 255, 255, 0.2);
        backdrop-filter: blur(8px);
        border-radius: 50%;
        width: 280px;
        height: 280px;
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
        margin: 30px auto;
        box-shadow: 0 0 50px rgba(0, 150, 255, 0.3),
                    inset 0 0 30px rgba(255, 255, 255, 0.1);
        text-align: center;
    }

    .value-text {
        font-size: 3rem;
        font-weight: bold;
        color: #4cc9f0;
        text-shadow: 0 0 10px rgba(76, 201, 240, 0.5);
    }

    .unit-text {
        font-size: 1.2rem;
        color: #ffffff;
    }

    /* ส่วนของ QR Code ด้านมุมขวา */
    .qr-container {
        position: fixed;
        top: 20px;
        right: 20px;
        background: rgba(255, 255, 255, 0.9);
        padding: 10px;
        border-radius: 10px;
        text-align: center;
        width: 130px;
        z-index: 100;
        box-shadow: 0 4px 15px rgba(0,0,0,0.5);
    }
    
    .qr-text {
        color: #000;
        font-size: 10px;
        font-weight: bold;
        margin-top: 5px;
    }

    /* หัวข้อ Expander ในหน้าที่ 2 */
    .st-ae {
        background-color: rgba(255, 255, 255, 0.05) !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
    }
    </style>
    """, unsafe_allow_html=True)

# --- ข้อมูลจำลอง (นำค่าจากโค้ดพยากรณ์ของคุณมาใส่ตรงนี้) ---
forecast_value = 2500  # จำนวนคน
error_range = "2,000 - 3,000" # ความคลาดเคลื่อน

# --- ส่วนของการแสดงผล QR Code ---
st.markdown("""
    <div class="qr-container">
        <img src="https://api.qrserver.com/v1/create-qr-code/?size=100x100&data=https://your-app-link.streamlit.app" width="100">
        <div class="qr-text">สแกนเพื่อใช้งานแอป</div>
    </div>
    """, unsafe_allow_html=True)

# --- เมนูหลัก ---
menu = st.sidebar.radio("เลือกหน้า", ["📍 หน้าแรก: ผลการพยากรณ์", "📖 หน้าที่สอง: ความรู้เรื่องโรค"])

if menu == "📍 หน้าแรก: ผลการพยากรณ์":
    st.markdown("<h1 style='text-align: center; color: white;'>พยากรณ์ผู้ป่วยไข้หวัดใหญ่ (ประเทศไทย)</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; color: #a0a0a0;'>ข้อมูลพยากรณ์ล่วงหน้าสำหรับสัปดาห์ถัดไป</p>", unsafe_allow_html=True)

    # แสดงผลในวงกลม 3D
    st.markdown(f"""
        <div class="glass-circle">
            <div style="color: white; font-size: 16px; margin-bottom: 5px;">สัปดาห์ถัดไป</div>
            <div class="value-text">{forecast_value:,}</div>
            <div class="unit-text">คน</div>
            <div style="color: #ff4b4b; font-size: 14px; margin-top: 15px;">ความคลาดเคลื่อน</div>
            <div style="color: white; font-size: 14px;">ช่วง {error_range} คน</div>
        </div>
    """, unsafe_allow_html=True)

    # กราฟเปรียบเทียบ (Responsive)
    st.subheader("📈 แนวโน้มจำนวนผู้ป่วย")
    # ข้อมูลจำลองสำหรับกราฟ
    chart_data = pd.DataFrame({
        'สัปดาห์': ['-3', '-2', '-1', 'ปัจจุบัน', 'สัปดาห์หน้า'],
        'จริง': [1200, 1500, 1400, 1800, None],
        'พยากรณ์': [None, None, None, 1800, forecast_value]
    })

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=chart_data['สัปดาห์'], y=chart_data['จริง'], name='จำนวนผู้ป่วยจริง', line=dict(color='#00d4ff', width=4)))
    fig.add_trace(go.Scatter(x=chart_data['สัปดาห์'], y=chart_data['พยากรณ์'], name='พยากรณ์สัปดาห์หน้า', line=dict(color='#ff4b4b', width=4, dash='dash')))
    
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        margin=dict(l=20, r=20, t=20, b=20),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
    )
    st.plotly_chart(fig, use_container_width=True)

else:
    st.title("🩺 ข้อมูลและความรู้เกี่ยวกับโรค")
    
    with st.expander("🤒 อาการของโรคไข้หวัดใหญ่"):
        st.write("""
        1. มีไข้สูงเฉียบพลัน ปวดเมื่อยตามตัว
        2. ปวดศีรษะ อ่อนเพลีย
        3. ไอแห้ง เจ็บคอ มีน้ำมูก
        """)

    with st.expander("🧬 สาเหตุของโรคไข้หวัดใหญ่"):
        st.write("""
        เกิดจากเชื้อไวรัสอินฟลูเอนซา (Influenza Virus) ซึ่งมีการแพร่กระจายผ่านละอองฝอยจากการไอหรือจาม 
        และการสัมผัสสิ่งของที่ปนเปื้อนเชื้อ
        """)

    with st.expander("🛡️ วิธีการป้องกัน"):
        st.write("""
        * ฉีดวัคซีนป้องกันไข้หวัดใหญ่ปีละครั้ง
        * หมั่นล้างมือบ่อยๆ ด้วยสบู่หรือแอลกอฮอล์เจล
        * สวมหน้ากากอนามัยในพื้นที่แออัด
        * หลีกเลี่ยงการใช้สิ่งของร่วมกับผู้อื่น
        """)