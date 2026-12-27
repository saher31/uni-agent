from app.rag.retriever import search


def test_search_finds_the_right_article():
    titles = [doc["title"] for doc in search("نسبة الحضور المطلوبة لدخول الامتحان النهائي")]
    assert any("مادة (11)" in title for title in titles)

    titles = [doc["title"] for doc in search("أقصى تقدير عند إعادة مقرر بعد الرسوب")]
    assert any("مادة (13)" in title for title in titles)
    