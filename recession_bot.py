import pandas_datareader.data as web
import datetime
import matplotlib.pyplot as plt
import pandas as pd

# ==========================================
# CONFIGURATION
# ==========================================
API_KEY = "32a5548a8760e50856fb272bdf00d3bb"

START_DATE = datetime.datetime(2000, 1, 1)
END_DATE = datetime.datetime.now()

print("--- 🤖 INITIATING RECESSION PREDICTOR ---")

# ==========================================
# 1. FETCH DATA (The Data Engineer Part)
# ==========================================
try:
    print(f"📡 Connecting to Federal Reserve Database...")
    
    # 'T10Y2Y' = 10-Year Treasury Minus 2-Year Treasury (The Yield Curve)
    # 'USREC'  = NBER based Recession Indicators (1 = Recession, 0 = Normal)
    df = web.DataReader(['T10Y2Y', 'USREC'], 'fred', START_DATE, END_DATE, api_key=API_KEY)
    
    print("✅ Data Downloaded Successfully.")
    print(df.tail()) # Show last 5 rows to prove it worked

except Exception as e:
    print("❌ ERROR: Did you paste your API Key?")
    print(f"Error details: {e}")
    exit()

# ==========================================
# 2. THE LOGIC (The Quant Part)
# ==========================================
# Clean missing values
df = df.dropna()

# ==========================================
# 3. VISUALIsATION (The Analyst Part)
# ==========================================
plt.figure(figsize=(12, 6))

# Plot the Yield Curve Spread (The Blue Line)
plt.plot(df.index, df['T10Y2Y'], label='10Y-2Y Spread', color='blue', linewidth=1.5)

# Add a horizontal line at 0 (The Danger Zone)
plt.axhline(0, color='red', linestyle='--', linewidth=1, label='Inversion Line (0%)')

# Highlight Recession Periods (The Grey Bars)
# We fill the area where USREC is 1 to show accuracy
plt.fill_between(df.index, -2, 4, where=(df['USREC'] == 1), 
                 color='grey', alpha=0.3, label='Actual Recessions')

# Styling
plt.title('The Recession Predictor: US Yield Curve (10Y - 2Y)', fontsize=14, fontweight='bold')
plt.ylabel('Spread Percentage')
plt.legend()
plt.grid(True, which='both', linestyle='--', linewidth=0.5)

# Show the plot
print("📊 Generating Dashboard...")
plt.show()