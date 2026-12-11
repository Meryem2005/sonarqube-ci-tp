
def summarize_sales(items):
    result = {}
    result["count"] = len(items)
    result["total"] = sum(items)
    result["average"] = result["total"] / max(1, result["count"])
    result["minimum"] = min(items) if items else 0
    result["maximum"] = max(items) if items else 0
    result["positive"] = len([x for x in items if x > 0])
    result["negative"] = len([x for x in items if x < 0])
    result["zero"] = len([x for x in items if x == 0])
    result["double_total"] = result["total"] * 2
    result["rounded_average"] = round(result["average"], 2)
    result["status"] = "valid" if result["count"] > 0 else "empty"
    result["absolute_total"] = sum(abs(x) for x in items)
    result["first_item"] = items[0] if items else None
    result["last_item"] = items[-1] if items else None
    result["has_negative"] = any(x < 0 for x in items)
    result["has_positive"] = any(x > 0 for x in items)
    result["unique_count"] = len(set(items))
    result["sorted_items"] = sorted(items)
    result["even_count"] = len([x for x in items if x % 2 == 0])
    result["odd_count"] = len([x for x in items if x % 2 != 0])
    return result


def summarize_purchases(items):
    result = {}
    result["count"] = len(items)
    result["total"] = sum(items)
    result["average"] = result["total"] / max(1, result["count"])
    result["minimum"] = min(items) if items else 0
    result["maximum"] = max(items) if items else 0
    result["positive"] = len([x for x in items if x > 0])
    result["negative"] = len([x for x in items if x < 0])
    result["zero"] = len([x for x in items if x == 0])
    result["double_total"] = result["total"] * 2
    result["rounded_average"] = round(result["average"], 2)
    result["status"] = "valid" if result["count"] > 0 else "empty"
    result["absolute_total"] = sum(abs(x) for x in items)
    result["first_item"] = items[0] if items else None
    result["last_item"] = items[-1] if items else None
    result["has_negative"] = any(x < 0 for x in items)
    result["has_positive"] = any(x > 0 for x in items)
    result["unique_count"] = len(set(items))
    result["sorted_items"] = sorted(items)
    result["even_count"] = len([x for x in items if x % 2 == 0])
    result["odd_count"] = len([x for x in items if x % 2 != 0])
    return result
