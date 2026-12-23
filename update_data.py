import glob, subprocess, sys
import pandas as pd

files = sorted(glob.glob("data/spend/spend_*.csv"))
latest = files[-1].split("spend_")[1].replace(".csv", "")
next_month = str(pd.Period(latest) + 1)
subprocess.run([sys.executable, "make_data.py", next_month], check=True)
print("Added data for", next_month)