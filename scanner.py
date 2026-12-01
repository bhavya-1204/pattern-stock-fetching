from pattern_fetching import index as pf
from weekly_rb import index as weekly_rb
from future_and_option import index as f_o
from vcp import index as vcp

pattern = pf()
weekly_pattern = weekly_rb()
vcp_type = vcp()
future_option = f_o()

if not pattern.empty:
    pattern.to_csv("output/latest_output.csv", index=False)
    print("Scan completed")
else:
    # still create file so Streamlit knows scan ran
    pattern.to_csv("output/latest_output.csv", index=False)
    print("No patterns found")

if not weekly_pattern.empty:
    weekly_pattern.to_csv("output/weekly_output.csv", index=False)
    print("Weekly Scan completed")
else:
    # still create file so Streamlit knows scan ran
    weekly_pattern.to_csv("output/weekly_output.csv", index=False)
    print("No weekly patterns found")

if not vcp_type.empty:
    vcp_type.to_csv("output/vcp_output.csv", index=False)
    print("VCP Scan completed")
else:
    # still create file so Streamlit knows scan ran
    vcp_type.to_csv("output/vcp_output.csv", index=False)
    print("No VCP pattern found")

if not future_option.empty:
    future_option.to_csv("output/future_output.csv", index=False)
    print("Future & Option Scan completed")
else:
    # still create file so Streamlit knows scan ran
    future_option.to_csv("output/future_output.csv", index=False)
    print("No Future & Option patterns found")
