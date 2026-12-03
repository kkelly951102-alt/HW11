# HW11｜第三題：折扣碼轉換報表
# 姓名：請自行填寫　學號：執行時輸入
# 程式檔名：q3_coupon_report.py

student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]
S = int(tail)
print("學號：", student_id, "學號末三碼：", tail, "S：", S)

records = [
    {"id": f"{student_id}-R1", "visits": 40+S, "raw_orders": str(4+S%3)},
    {"id": f"{student_id}-R2", "visits": 20+S, "raw_orders": "0"},
    {"id": f"{student_id}-R3", "visits": 30+S, "raw_orders": ""},
    {"id": f"{student_id}-R4", "visits": 10+S, "raw_orders": None},
    {"id": f"{student_id}-R5", "visits": 10+S, "raw_orders": "-1"},
    {"id": f"{student_id}-R6", "visits": 2, "raw_orders": "3"},
    {"id": f"{student_id}-R7", "visits": 0, "raw_orders": "0"},
    {"id": f"{student_id}-R8", "visits": 10+S, "raw_orders": "2.5"},
    {"id": f"{student_id}-R9", "visits": 10+S, "raw_orders": str(2+S%2)},
]

for test_name in ["測試一", "測試二"]:
    if test_name == "測試二":
        # 題目指定的唯一資料更正
        records[5]["visits"] = 3

    counts = {"有效": 0, "缺漏": 0, "格式錯誤": 0, "範圍錯誤": 0}
    total_visits = 0
    total_orders = 0

    print("\n學號", student_id, test_name, "R6設定", records[5])
    for record in records:
        raw_orders = record["raw_orders"]
        visits = record["visits"]

        if raw_orders is None:
            status = "缺漏"
            counts[status] += 1
            print(record["id"], "狀態 =", status)
            continue

        try:
            orders = int(raw_orders)
        except ValueError:
            status = "格式錯誤"
            counts[status] += 1
            print(record["id"], "狀態 =", status)
            continue

        if orders < 0 or orders > visits:
            status = "範圍錯誤"
            counts[status] += 1
            print(record["id"], "狀態 =", status)
            continue

        status = "有效"
        counts[status] += 1
        total_visits += visits
        total_orders += orders

        if visits == 0:
            row_rate = None
        else:
            row_rate = orders / visits

        print(record["id"], "狀態 =", status, "兌換次數 =", orders, "單筆轉換率 =", row_rate)

    if total_visits == 0:
        overall_rate = None
    else:
        overall_rate = total_orders / total_visits

    print("有效筆數：", counts["有效"])
    print("缺漏筆數：", counts["缺漏"])
    print("格式錯誤筆數：", counts["格式錯誤"])
    print("範圍錯誤筆數：", counts["範圍錯誤"])
    print("四類合計：", sum(counts.values()), "資料總筆數：", len(records))
    print("有效總到站人次：", total_visits)
    print("有效總兌換次數：", total_orders)
    print("有效資料加總轉換率：", overall_rate)

# 合法的零兌換是有效資料：刪除它會同時減少分子中的 0 與分母中的該筆 visits，
# 因此加總轉換率可能改變；不能把文字 "0" 當成缺漏。
