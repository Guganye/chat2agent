from pathlib import Path
from typing import Optional

def read_file(path: str, cwd: Optional[str] = None) -> str:
    """
    读取文件内容并返回。

    Args:
        path: 文件路径（相对或绝对）
        cwd: 工作目录；未提供且 path 为相对路径时，从 DEFAULT_OUTPUT_DIR 读取

    Returns:
        文件全文
    """
    if cwd:
        file_path = Path(cwd) / path
    else:
        file_path = Path(path)

    file_path = file_path.resolve()

    return file_path.read_text(encoding="utf-8")
