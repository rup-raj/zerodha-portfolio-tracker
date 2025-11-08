from datetime import datetime
from src.get_current_holdings import fetch_holdings
from src.export_to_excel import excel_export
from utils.helpers import log_event

def main():
    try:
        holdings = fetch_holdings()
        # Create dynamic filename with date
        date_str = datetime.now().strftime("%Y%m%d")

        excel_file = f"data/Portfolio_Holdings_{date_str}.xlsx"
        sheet_name = "Portfolio_Summary"
        excel_export(excel_file, sheet_name, holdings)
        log_event("Portfolio updated successfully.")
    except Exception as e:
        log_event(f"Error occurred: {e}", level="error")
        raise

if __name__ == "__main__":
    main()
