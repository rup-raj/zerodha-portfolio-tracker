import pandas as pd
from utils.helpers import log_event

def excel_export(excel_file, sheet_name, holdings):
    """
    Update and calculate columns and export in Excel based on holdings data.
    """
    df = pd.DataFrame(holdings)
    df = df[["tradingsymbol", "exchange", "quantity", "average_price", "last_price", "pnl"]]

    # Give relevant column name
    df.rename(columns={
        "tradingsymbol": "Stock Name",
        "exchange": "Exchange",
        "quantity": "Quantity",
        "average_price": "Avg Buy Price (₹)",
        "last_price": "Current Price (₹)",
        "pnl": "Profit/Loss (₹)"
    }, inplace=True)

    # Add calculated fields
    df["Invested Amount (₹)"] = df["Quantity"] * df["Avg Buy Price (₹)"]
    df["Current Value (₹)"] = df["Quantity"] * df["Current Price (₹)"]
    df["Profit/Loss (%)"] = (df["Profit/Loss (₹)"] / df["Invested Amount (₹)"] * 100).round(2)

    # Format numbers
    df["Avg Buy Price (₹)"] = df["Avg Buy Price (₹)"].round(2)
    df["Current Price (₹)"] = df["Current Price (₹)"].round(2)
    df["Invested Amount (₹)"] = df["Invested Amount (₹)"].round(2)
    df["Current Value (₹)"] = df["Current Value (₹)"].round(2)
    df["Profit/Loss (₹)"] = df["Profit/Loss (₹)"].round(2)

    # Add summary row at the bottom
    summary = {
        "Stock Name": "TOTAL",
        "Invested Amount (₹)": df["Invested Amount (₹)"].sum(),
        "Current Value (₹)": df["Current Value (₹)"].sum(),
        "Profit/Loss (₹)": df["Profit/Loss (₹)"].sum(),
    }
    df = pd.concat([df, pd.DataFrame([summary])], ignore_index=True)

    try:
        df.to_excel(excel_file, sheet_name=sheet_name, index=False)
        log_event(f"Portfolio snapshot saved as: {excel_file}")

    except PermissionError:
        log_event(f" File '{excel_file}' is open. Please close it in Excel and re-run the script.")
