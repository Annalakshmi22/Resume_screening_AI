import os

def format_percentage(score):
    """Convert score to percentage format"""
    return f"{round(score * 100, 2)}%"

def clean_filename(filename):
    """Remove file extension for display"""
    return os.path.splitext(filename)[0]

def validate_file_type(filename):
    """Check if file type is supported"""
    allowed_extensions = [".pdf", ".docx"]
    return any(filename.endswith(ext) for ext in allowed_extensions)

def highlight_top_candidate(ranked_list):
    """Return top candidate"""
    if ranked_list:
        return ranked_list[0]
    return None

def sort_by_score_desc(ranked_list):
    """Sort candidates by score descending"""
    return sorted(ranked_list, key=lambda x: x[1], reverse=True)