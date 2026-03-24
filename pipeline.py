import re
import time
import pandas as pd
from crawl import get_article_links, crawl_article


# ===== detect loại tội phạm =====
def detect_crime_type(text):
    text = text.lower()

    if "ma túy" in text:
        return "drug"
    elif "đánh nhau" in text or "ẩu đả" in text:
        return "violence"
    elif "giết" in text or "tử vong" in text:
        return "murder"
    elif "đua xe" in text:
        return "racing"
    elif "cờ bạc" in text or "cá độ" in text:
        return "gambling"
    
    return "other"


# ===== extract địa điểm =====
def extract_location(text):
    text = text.lower()

    # pattern tìm tất cả cụm bắt đầu bằng "tại", "ở", "địa điểm"
    patterns = [
        r"tại ([^,.]+)",
        r"ở ([^,.]+)",
        r"địa điểm ([^,.]+)"
    ]

    locations = []

    for p in patterns:
        matches = re.findall(p, text)
        if matches:
            locations.extend(matches)

    # loại bỏ trùng lặp, gộp thành chuỗi cách nhau bằng |
    locations = list(set([loc.strip() for loc in locations if loc.strip() != ""]))
    
    return " | ".join(locations)


# ===== extract thời gian =====
def extract_time(text):
    match = re.search(r"\d{1,2}/\d{1,2}", text)
    if match:
        return match.group(0)
    return ""


# ===== MAIN =====
def main():
    print("Đang lấy danh sách link...")
    links = get_article_links()

    print(f"Tìm được {len(links)} link")

    data = []

    for link in links:
        try:
            article = crawl_article(link)
            content = article["content"]

            data.append({
                "url": link,
                "title": article["title"],
                "crime_type": detect_crime_type(content),
                "location_text": extract_location(content),
                "time_text": extract_time(content)
            })

            print("Done:", link)

        except Exception as e:
            print("Error:", link, e)

    df = pd.DataFrame(data)
    df.to_csv(r"C:\Users\HoangNDL\OneDrive\Desktop\data.csv", index=False, encoding="utf-8-sig")

    print("✅ Đã lưu data.csv")


if __name__ == "__main__":
    main()