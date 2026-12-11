from src.duplicated_code import (
    summarize_sales,
    summarize_purchases,
)


def test_summarize_sales():
    result = summarize_sales([10, -2, 0])

    assert result["count"] == 3
    assert result["total"] == 8
    assert result["positive"] == 1
    assert result["negative"] == 1
    assert result["zero"] == 1
    assert result["status"] == "valid"


def test_summarize_sales_empty():
    result = summarize_sales([])

    assert result["count"] == 0
    assert result["status"] == "empty"


def test_summarize_purchases():
    result = summarize_purchases([10, -2, 0])

    assert result["count"] == 3
    assert result["total"] == 8
    assert result["positive"] == 1
    assert result["negative"] == 1
    assert result["zero"] == 1
    assert result["status"] == "valid"


def test_summarize_purchases_empty():
    result = summarize_purchases([])

    assert result["count"] == 0
    assert result["status"] == "empty"