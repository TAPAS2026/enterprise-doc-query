import pandas as pd

def load_excel(file_path: str, sheet_name: str = None) -> str:
    """
    Load an Excel file (.xls, .xlsx) and return its content as a string.
    """
    try:
        df = pd.read_excel(file_path, sheet_name=sheet_name)
        # Convert DataFrame to readable text
        text = df.to_string(index=False)
        return text
    except Exception as e:
        print(f"Error loading Excel file: {e}")
        return ""
