def load_txt(file_path: str) -> str:
    """
    Load a plain text (.txt) file and return its content as a string.

    Args:
        file_path (str): Path to the text file.

    Returns:
        str: Content of the text file.
    """
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            text = f.read()
        return text
    except Exception as e:
        print(f"Error loading TXT file: {e}")
        return ""
