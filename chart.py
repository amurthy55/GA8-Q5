# chart.py
# Bayer Group - Customer Analytics Visualization
# Email: 25ds2000003@ds.study.iitm.ac.in

import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# ---------------------------
# 1. Generate Synthetic Data
# ---------------------------
np.random.seed(42)

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

segments = ["Premium", "Regular", "Budget"]

data = []
for s in segments:
    base = np.random.uniform(180, 260) if s == "Premium" else \
           np.random.uniform(120, 180) if s == "Regular" else \
           np.random.uniform(70, 100)
    
    seasonal_offsets = np.array([0, 5, 10, 15, 20, 25, 22, 18, 14, 30, 45, 60])
    reven = base + seasonal_offsets + np.random.normal(0, 6, 12)

    for m, r in zip(months, reven):
        data.append([m, s, round(r, 2)])

df = pd.DataFrame(data, columns=["Month", "Segment", "Revenue"])
df["Month"] = pd.Categorical(df["Month"], categories=months, ordered=True)

# ---------------------------
# 2. Styling
# ---------------------------
sns.set_style("whitegrid")
sns.set_context("talk", font_scale=0.9)

# ---------------------------
# 3. Create Visualization
# ---------------------------
plt.figure(figsize=(8, 8))  # 512 × 512 px @ DPI 64
sns.lineplot(
    data=df,
    x="Month",
    y="Revenue",
    hue="Segment",
    marker="o",
    palette="Set2",
    linewidth=2
)

plt.title("Monthly Revenue Trend Across Customer Segments", fontsize=16)
plt.ylabel("Revenue (in $K)")
plt.xlabel("Month")
plt.legend(title="Customer Segment", loc="upper left")

# ---------------------------
# 4. Export as EXACT 512×512
# ---------------------------
plt.savefig("chart.png", dpi=64)  # NO bbox_inches
plt.close()
