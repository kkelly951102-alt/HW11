# HW11｜第一題：廣告素材決策
# 姓名：請自行填寫　學號：執行時輸入
# 程式檔名：q1_ad_decision.py

student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]
S = int(tail)
print("學號：", student_id, "學號末三碼：", tail, "S：", S)

N = 100 + S
CPA_LIMIT = 80 + S
ads = [
    {"id": f"{student_id}-A", "impressions": 0, "clicks": 0, "spend": 0, "orders": 0},
    {"id": f"{student_id}-B", "impressions": 100*N, "clicks": 2*N, "spend": CPA_LIMIT, "orders": 0},
    {"id": f"{student_id}-C", "impressions": 100*N, "clicks": 2*N, "spend": 2*CPA_LIMIT, "orders": 2},
    {"id": f"{student_id}-D", "impressions": 100*N, "clicks": N*(1+S%2), "spend": CPA_LIMIT, "orders": 2},
    {"id": f"{student_id}-E", "impressions": 100*N, "clicks": 3*N, "spend": 2*CPA_LIMIT + 2*(S%3-1), "orders": 2},
]

# 測試一
CTR_MIN = 0.02
print("\n學號", student_id, "測試一", "CTR門檻", CTR_MIN, "CPA門檻", CPA_LIMIT)
for ad in ads:
    if ad["impressions"] == 0:
        ctr = None
    else:
        ctr = ad["clicks"] / ad["impressions"]

    if ad["orders"] == 0:
        cpa = None
    else:
        cpa = ad["spend"] / ad["orders"]

    if ad["impressions"] == 0:
        decision = "尚無曝光"
    elif ctr >= CTR_MIN and ad["orders"] > 0 and cpa <= CPA_LIMIT:
        decision = "加碼"
    elif ctr >= CTR_MIN:
        decision = "改落地頁"
    else:
        decision = "換素材"

    print(ad["id"], "CTR =", ctr, "CPA =", cpa, "決策 =", decision)

# 測試二：只調整 CTR 門檻，其他資料不變
CTR_MIN = 0.025
print("\n學號", student_id, "測試二", "CTR門檻", CTR_MIN, "CPA門檻", CPA_LIMIT)
for ad in ads:
    if ad["impressions"] == 0:
        ctr = None
    else:
        ctr = ad["clicks"] / ad["impressions"]

    if ad["orders"] == 0:
        cpa = None
    else:
        cpa = ad["spend"] / ad["orders"]

    if ad["impressions"] == 0:
        decision = "尚無曝光"
    elif ctr >= CTR_MIN and ad["orders"] > 0 and cpa <= CPA_LIMIT:
        decision = "加碼"
    elif ctr >= CTR_MIN:
        decision = "改落地頁"
    else:
        decision = "換素材"

    print(ad["id"], "CTR =", ctr, "CPA =", cpa, "決策 =", decision)

# 原錯誤程式的兩個主要問題：
# 1. impressions=0 時直接除法會 ZeroDivisionError，應先判斷曝光數。
# 2. orders=0 時直接計算 spend/orders 會 ZeroDivisionError；而且原本用 or，
#    會讓有訂單的條件短路成加碼，未正確同時檢查 CTR 與 CPA。
