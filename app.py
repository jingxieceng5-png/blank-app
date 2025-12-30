import streamlit as st
import pandas as pd
from datetime import datetime, timedelta
import os

# ==========================================
# 第一階段：環境與標題 (15+15分)
# ==========================================
st.set_page_config(page_title="智慧記帳系統", layout="wide")
st.title("💰 智慧記帳 App")

# 設定 CSV 檔案儲存路徑
DATA_FILE = "accounting_records.csv"

# 初始化資料：讀取舊有 CSV 或建立新表
if os.path.exists(DATA_FILE):
    df = pd.read_csv(DATA_FILE)
    df['日期'] = pd.to_datetime(df['日期']).dt.date
else:
    df = pd.DataFrame(columns=['日期', '類別', '金額'])

# ==========================================
# 第二階段：介面佈局與輸入功能 (20分)
# ==========================================
st.sidebar.header("📥 新增支出紀錄")

with st.sidebar:
    input_date = st.date_input("1. 選擇日期", datetime.now().date())
    input_cat = st.selectbox("2. 選擇類別", ["食", "衣", "住", "行", "育", "樂"])
    input_amt = st.number_input("3. 輸入金額", min_value=0, step=1)
    
    if st.button("➕ 新增支出"):
        # 建立新列
        new_record = pd.DataFrame([[input_date, input_cat, input_amt]], columns=['日期', '類別', '金額'])
        df = pd.concat([df, new_record], ignore_index=True)
        # 儲存至 CSV (BBB方案：檔案儲存)
        df.to_csv(DATA_FILE, index=False)
        st.success(f"成功記錄：{input_cat} {input_amt}元")
        st.rerun()

# ==========================================
# 第三階段：統計功能 (20分)
# ==========================================
st.subheader("📊 統計功能")

# 期間切換選單
period = st.selectbox("選擇統計期間", ["今日", "三天內", "一週內", "一月內", "一年內"])
today = datetime.now().date()

# 時間過濾邏輯
if period == "今日":
    mask = df['日期'] == today
elif period == "三天內":
    mask = df['日期'] >= (today - timedelta(days=3))
elif period == "一週內":
    mask = df['日期'] >= (today - timedelta(days=7))
elif period == "一月內":
    mask = df['日期'] >= (today - timedelta(days=30))
else:
    mask = df['日期'] >= (today - timedelta(days=365))

filtered_df = df[mask]

# 顯示統計數據與圖表 (BBB方案：圖表化)
if not filtered_df.empty:
    c1, c2 = st.columns([1, 1])
    with c1:
        st.write(f"### {period}總計：${filtered_df['金額'].sum()}")
        cat_sum = filtered_df.groupby('類別')['金額'].sum()
        st.table(cat_sum)
    with c2:
        st.bar_chart(cat_sum)
else:
    st.info(f"目前在『{period}』這段期間沒有任何消費記錄。")

st.divider()

# ==========================================
# 加分項目：記錄管理功能 (10分)
# ==========================================
st.subheader("⚙️ 記錄管理")
if not df.empty:
    st.write("點選下方清單編號即可刪除單筆資料：")
    # 顯示所有資料夾 (BBB方案：索引刪除)
    st.dataframe(df, use_container_width=True)
    
    delete_index = st.number_input("輸入要刪除的編號 (Index)", min_value=0, max_value=len(df)-1, step=1)
    if st.button("🗑️ 刪除選定紀錄"):
        df = df.drop(index=delete_index)
        df.to_csv(DATA_FILE, index=False)
        st.warning(f"編號 {delete_index} 已刪除")
        st.rerun()
else:
    st.write("目前資料庫是空的。")
