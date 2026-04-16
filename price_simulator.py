import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

# --- 核心邏輯層 (Business Logic) ---
class PricingModel:
    def __init__(self, shipments, users):
        self.shipments = shipments
        self.users = users

    def get_costs(self):
        return {
            'CargoWise': self.shipments * 15 * 32,      # CVP: $15 USD/單
            'GoFreight': 30000 + (self.users * 3000),  # SaaS: 基本費 + 人頭
            'Local_Vendor': 15000                      # 維護費 (攤提後)
        }

# --- 展示層 (Presentation Layer) ---
def main():
    st.set_page_config(page_title="2026 Logistics Price Matrix Analysis")
    st.title("📊 物流平台 TCO 成本模擬分析")
    st.markdown("針對 **CargoWise, GoFreight, 介宏/良美** 的定價模型進行規模化模擬。")

    # 側邊欄調整參數 (讓面試官看到你可以動態呈現)
    st.sidebar.header("參數設定")
    shipment_max = st.sidebar.slider("最大月貨量 (Monthly Volume)", 100, 2000, 1000)
    current_users = st.sidebar.number_input("預期使用者人數 (Num of Users)", 1, 100, 10)

    # 計算數據
    data = []
    for s in range(50, shipment_max + 1, 50):
        costs = PricingModel(s, current_users).get_costs()
        costs['Shipments'] = s
        data.append(costs)
    
    df = pd.DataFrame(data)

    # 1. 數據表格
    st.subheader(f"當前模擬：{current_users} 位使用者")
    st.dataframe(df.style.highlight_max(axis=0), use_container_width=True)

    # 2. 視覺化圖表
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(df['Shipments'], df['CargoWise'], label='CargoWise (CVP)', marker='o', color='#1f77b4')
    ax.plot(df['Shipments'], df['GoFreight'], label='GoFreight (Subscription)', marker='s', color='#ff7f0e')
    ax.plot(df['Shipments'], df['Local_Vendor'], label='Local Vendor (Maintenance)', ls='--', color='#2ca02c')
    
    ax.set_title("Cost Escalation Analysis (TWD)")
    ax.set_xlabel("Monthly Shipment Volume")
    ax.set_ylabel("Monthly Total Cost")
    ax.legend()
    ax.grid(True, alpha=0.3)
    
    st.pyplot(fig)
    
    # 3. 商業洞察
    st.info("""
    **分析結論：**
    - **低運量階段**：在地系統 (Local Vendor) 具有絕對成本優勢，但需考量數位化擴充性。
    - **中運量階段**：GoFreight 的訂閱制提供穩定的預算預測，且 UI 優勢能降低新進人員培訓成本。
    - **高運量/跨國階段**：雖然 CargoWise 費用較高，但其無人頭費限制且具備高度自動化報關，在高運量下能創造最佳人效。
    """)

if __name__ == "__main__":
    main()