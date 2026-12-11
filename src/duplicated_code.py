
def summarize_sales(sales):
    result = {}
    result["count"] = len(sales)
    result["total"] = sum(sales)
    result["average"] = result["total"] / max(1, result["count"])
    result["minimum"] = min(sales) if sales else 0
    result["maximum"] = max(sales) if sales else 0
    result["positive"] = len([x for x in sales if x > 0])
    result["negative"] = len([x for x in sales if x < 0])
    result["zero"] = len([x for x in sales if x == 0])
    result["double_total"] = result["total"] * 2
    result["rounded_average"] = round(result["average"], 2)
    result["status"] = "valid" if result["count"] > 0 else "empty"
    return result


def summarize_purchases(purchases):
    result = {}
    result["count"] = len(purchases)
    result["total"] = sum(purchases)
    result["average"] = result["total"] / max(1, result["count"])
    result["minimum"] = min(purchases) if purchases else 0
    result["maximum"] = max(purchases) if purchases else 0
    result["positive"] = len([x for x in purchases if x > 0])
    result["negative"] = len([x for x in purchases if x < 0])
    result["zero"] = len([x for x in purchases if x == 0])
    result["double_total"] = result["total"] * 2
    result["rounded_average"] = round(result["average"], 2)
    result["status"] = "valid" if result["count"] > 0 else "empty"
    return result

