def search_by_category(items, category):
    return [dvd for dvd in items if category.lower() in dvd.category.lower()]

def search_by_title(items, keyword):
    """Tìm các mục (DVD) có tiêu đề chứa từ khóa (không phân biệt hoa/thường).

    Args:
        items: Danh sách các đối tượng DVD (có thuộc tính `title`).
        keyword: Chuỗi từ khóa cần tìm.

    Returns:
        Danh sách các đối tượng DVD khớp tiêu đề.
    """
    if not keyword or not keyword.strip():
        return []
    key = " ".join(keyword.lower().split())
    return [item for item in items if key in " ".join(item.title.lower().split())]