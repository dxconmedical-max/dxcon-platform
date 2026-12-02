"""Rule-based "find a test in Vietnamese" helper (no external AI, no patient data).

A visitor types a need ("kiểm tra tiểu đường", "gan", "tổng quát"); we match it to a small curated list of
topics and suggest typical test groups, then look up matching tests in the catalog by name.
The topic list is general information for orientation only, not a diagnosis. A lab professional should review it.
"""

from __future__ import annotations

import re
import unicodedata

DISCLAIMER = (
    "Gợi ý tham khảo, không thay thế tư vấn của bác sĩ. "
    "Bạn cần được bác sĩ tư vấn trực tiếp để chỉ định xét nghiệm phù hợp với tình trạng của mình. "
    "Nếu bạn đang có triệu chứng bất thường hoặc khẩn cấp, hãy đến cơ sở y tế."
)

# Health-insurance (BHYT) note. Only the exclusions confirmed from the published list are stated; whether a
# given test is paid by BHYT depends on the facility and the doctor's indication, so we send people to ask.
BHYT_NOTE = (
    "Bảo hiểm y tế (BHYT) chi trả theo phạm vi được hưởng tại cơ sở khám chữa bệnh. "
    "Khám sức khỏe không thuộc phạm vi thanh toán của BHYT. "
    "Để biết xét nghiệm nào được BHYT chi trả, hãy hỏi bác sĩ hoặc cơ sở khám chữa bệnh có hợp đồng BHYT của bạn."
)

# Official source of the topic content. Only topics whose source has actually been opened and checked carry one.
# TODO(review): the topics without a source are general orientation and still need to be matched to official
# guidelines (Ministry of Health, https://kcb.vn/phac-do lists only a few) and the BHYT service list.
SOURCE_HEPATITIS_B = {
    "title": "Bộ Y tế, Hướng dẫn chẩn đoán và điều trị viêm gan vi rút B (2026, theo kcb.vn là Quyết định 1740/QĐ-BYT)",
    "url": "https://www.benhnhietdoi.vn/wp-content/uploads/2026/06/BYT.-QD-ban-hanh-HDCDT-viem-gan-vi-rut-B-final-2.signed.pdf",
}

SOURCE_KIDNEY = {
    "title": "Bộ Y tế, Quyết định 2388/QĐ-BYT năm 2024 (hướng dẫn chẩn đoán và điều trị bệnh thận mạn), mục Phác đồ của kcb.vn",
    "url": "https://kcb.vn/phac-do",
}

SOURCE_DIABETES = {
    "title": "Bộ Y tế, Quyết định 5481/QĐ-BYT năm 2020 (hướng dẫn chẩn đoán và điều trị đái tháo đường típ 2)",
    "url": "https://hoatieu.vn/phap-luat/quyet-dinh-5481-qd-byt-huong-dan-chan-doan-va-dieu-tri-dai-thao-duong-tip-2-205232",
}

# keywords are written without diacritics (queries are normalised the same way).
# test_terms are matched against catalog test names/codes (also without diacritics).
TOPICS: list[dict] = [
    {
        "id": "general",
        "title": "Kiểm tra sức khỏe tổng quát",
        "keywords": ["tong quat", "kham tong quat", "kiem tra suc khoe", "dinh ky", "health check"],
        "about": "Nhóm xét nghiệm cơ bản thường dùng để kiểm tra định kỳ.",
        "tests": ["Công thức máu", "Đường huyết", "Mỡ máu", "Chức năng gan", "Chức năng thận", "Tổng phân tích nước tiểu"],
        "test_terms": ["cong thuc mau", "cbc", "glucose", "duong huyet", "cholesterol", "ast", "alt", "creatinin", "nuoc tieu"],
    },
    {
        "id": "diabetes",
        "title": "Đường huyết và tiểu đường",
        "keywords": ["tieu duong", "duong huyet", "duong mau", "dai thao duong", "hba1c", "glucose", "tien tieu duong"],
        "about": "Chẩn đoán đái tháo đường dựa vào glucose huyết tương lúc đói, HbA1c hoặc nghiệm pháp dung nạp glucose 75g; việc đọc kết quả và kết luận do bác sĩ thực hiện.",
        "source": SOURCE_DIABETES,
        "tests": ["Glucose huyết tương lúc đói", "HbA1c", "Nghiệm pháp dung nạp glucose 75g"],
        "test_terms": ["hba1c", "glucose", "duong huyet"],
    },
    {
        "id": "lipids",
        "title": "Mỡ máu",
        "keywords": ["mo mau", "cholesterol", "lipid", "tim mach", "triglyceride"],
        "about": "Đánh giá các thành phần mỡ trong máu, thường liên quan đến nguy cơ tim mạch.",
        "tests": ["Cholesterol toàn phần", "HDL-C", "LDL-C", "Triglyceride"],
        "test_terms": ["cholesterol", "hdl", "ldl", "triglyceride", "lipid"],
    },
    {
        "id": "liver",
        "title": "Chức năng gan",
        "keywords": ["gan", "men gan", "chuc nang gan", "ast", "alt", "ruou bia"],
        "about": "Đánh giá men gan và một số chỉ số liên quan đến gan.",
        "tests": ["AST (SGOT)", "ALT (SGPT)", "GGT", "Bilirubin"],
        "test_terms": ["ast", "alt", "ggt", "bilirubin", "sgot", "sgpt"],
    },
    {
        "id": "hepatitis_b",
        "title": "Viêm gan B",
        "keywords": ["viem gan b", "hbsag", "hbv", "viem gan"],
        "about": (
            "Theo hướng dẫn của Bộ Y tế, HBsAg là xét nghiệm tối thiểu để sàng lọc; anti-HBs và anti-HBc làm nếu có điều kiện. "
            "Các nhóm được khuyến cáo sàng lọc gồm người sinh trước năm 2003, phụ nữ mang thai, người có men gan tăng, "
            "bạn tình và thành viên gia đình người nhiễm. Việc đọc kết quả và chỉ định tiếp theo do bác sĩ quyết định."
        ),
        "source": SOURCE_HEPATITIS_B,
        "tests": ["HBsAg", "Anti-HBs (nếu có điều kiện)", "Anti-HBc (nếu có điều kiện)"],
        "test_terms": ["hbsag", "anti hbs", "anti-hbs", "anti hbc", "anti-hbc", "hbv", "viem gan"],
    },
    {
        "id": "kidney",
        "title": "Chức năng thận",
        "keywords": ["than", "chuc nang than", "creatinin", "ure", "suy than", "benh than man"],
        "about": (
            "Hướng dẫn của Bộ Y tế về bệnh thận mạn dùng creatinin máu để ước tính độ lọc cầu thận (eGFR) "
            "và tỉ số albumin/creatinin niệu để đánh giá tổn thương thận. Việc kết luận do bác sĩ thực hiện."
        ),
        "source": SOURCE_KIDNEY,
        "tests": ["Creatinin máu và eGFR", "Albumin/creatinin niệu (uACR)"],
        "test_terms": ["creatinin", "egfr", "albumin", "acr", "ure", "urea"],
    },
    {
        "id": "gout",
        "title": "Gout (axit uric)",
        "keywords": ["gout", "gut", "axit uric", "acid uric", "uric"],
        "about": "Đo nồng độ axit uric trong máu.",
        "tests": ["Axit uric"],
        "test_terms": ["uric"],
    },
    {
        "id": "thyroid",
        "title": "Tuyến giáp",
        "keywords": ["tuyen giap", "giap", "tsh", "cuong giap", "suy giap", "buou co"],
        "about": "Đánh giá hoạt động của tuyến giáp.",
        "tests": ["TSH", "FT4", "FT3"],
        "test_terms": ["tsh", "ft4", "ft3", "giap"],
    },
    {
        "id": "anemia",
        "title": "Thiếu máu",
        "keywords": ["thieu mau", "cong thuc mau", "hong cau", "huyet sac to", "thieu sat"],
        "about": "Công thức máu và kiểm tra dự trữ sắt.",
        "tests": ["Công thức máu", "Sắt huyết thanh", "Ferritin"],
        "test_terms": ["cong thuc mau", "cbc", "ferritin", "sat"],
    },
    {
        "id": "vitamin_d",
        "title": "Vitamin D",
        "keywords": ["vitamin d", "vitamin", "xuong", "loang xuong", "canxi"],
        "about": "Đánh giá nồng độ vitamin D và canxi.",
        "tests": ["Vitamin D (25-OH)", "Canxi"],
        "test_terms": ["vitamin d", "25-oh", "canxi", "calcium"],
    },
    {
        "id": "pregnancy",
        "title": "Thử thai và theo dõi thai",
        "keywords": ["thu thai", "co thai", "mang thai", "beta hcg", "hcg"],
        "about": "Xác định có thai bằng xét nghiệm máu.",
        "tests": ["Beta hCG"],
        "test_terms": ["hcg"],
    },
    {
        "id": "urine",
        "title": "Nước tiểu",
        "keywords": ["nuoc tieu", "tieu buot", "tieu rat", "tiet nieu", "nhiem trung tieu"],
        "about": "Phân tích nước tiểu cơ bản.",
        "tests": ["Tổng phân tích nước tiểu"],
        "test_terms": ["nuoc tieu", "urine"],
    },
]


def normalize(text: str) -> str:
    text = str(text or "").replace("đ", "d").replace("Đ", "D")
    text = unicodedata.normalize("NFKD", text)
    text = "".join(ch for ch in text if not unicodedata.combining(ch))
    return re.sub(r"\s+", " ", text.lower()).strip()


def match_topics(query: str, limit: int = 4) -> list[dict]:
    q = normalize(query)
    if len(q) < 2:
        return []
    padded = f" {q} "
    scored: list[tuple[int, dict]] = []
    for topic in TOPICS:
        score = 0
        for kw in topic["keywords"]:
            if f" {kw} " in padded:  # whole words/phrases only ("gan" must not match "ngan")
                score = max(score, len(kw))  # longer phrase = more specific match
        if score:
            scored.append((score, topic))
    scored.sort(key=lambda item: -item[0])
    return [topic for _, topic in scored[:limit]]


def find_catalog_tests(topic: dict, catalog_rows, limit: int = 6, per_term: int = 2) -> list[dict]:
    """Pick catalog rows matching the topic's terms, term by term (in the order listed).

    Each term contributes at most `per_term` rows, shortest names first, so one family of tests
    (for example many "Glucose sau ăn ..." variants) cannot crowd out the others (for example HbA1c).
    """
    prepared = [(row, normalize(f"{row.name} {row.code}")) for row in catalog_rows]
    found: list[dict] = []
    seen: set[str] = set()
    for term in topic["test_terms"]:
        matches = [(row, hay) for row, hay in prepared if term in hay and row.code not in seen]
        matches.sort(key=lambda item: (len(str(item[0].name)), str(item[0].name)))
        for row, _ in matches[:per_term]:
            seen.add(row.code)
            found.append({"code": row.code, "name": row.name, "category": row.category, "sample_type": row.sample_type})
            if len(found) >= limit:
                return found
    return found


def search(query: str, catalog_rows) -> dict:
    topics = match_topics(query)
    return {
        "query": str(query or "")[:100],
        "disclaimer": DISCLAIMER,
        "bhyt_note": BHYT_NOTE,
        "topics": [
            {
                "id": t["id"],
                "title": t["title"],
                "about": t["about"],
                "source": t.get("source"),
                "typical_tests": t["tests"],
                "catalog_tests": find_catalog_tests(t, catalog_rows),
            }
            for t in topics
        ],
    }
