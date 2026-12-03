# HW11｜第二題：再行銷邀請名單
# 姓名：請自行填寫　學號：執行時輸入
# 程式檔名：q2_remarketing_list.py

student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]
S = int(tail)
print("學號：", student_id, "學號末三碼：", tail, "S：", S)

BUDGET = 100 + S
candidates = [
    {"id": f"{student_id}-A", "cost": BUDGET//2, "unsubscribed": False},
    {"id": f"{student_id}-A", "cost": BUDGET//2, "unsubscribed": False},
    {"id": f"{student_id}-B", "cost": 1, "unsubscribed": True},
    {"id": f"{student_id}-C", "cost": BUDGET+1, "unsubscribed": False},
    {"id": f"{student_id}-D", "cost": BUDGET-BUDGET//2, "unsubscribed": False},
    {"id": f"{student_id}-E", "cost": 0, "unsubscribed": False},
    {"id": f"{student_id}-F", "cost": 1, "unsubscribed": False},
    {"id": f"{student_id}-G", "cost": 0, "unsubscribed": False},
]

# 依題目要求使用同一份原始名單，分別跑兩組測試
for test_name, MAX_SENDS in [("測試一", 3), ("測試二", 4)]:
    remaining = BUDGET
    sent_ids = []
    sent_set = []
    total_spent = 0
    i = 0
    checked = 0

    print("\n學號", student_id, test_name, "預算", BUDGET, "人數上限", MAX_SENDS)
    while i < len(candidates):
        # 成功發送人數已達上限，就停止檢查後續名單
        if len(sent_ids) >= MAX_SENDS:
            break

        person = candidates[i]
        checked += 1
        person_id = person["id"]
        cost = person["cost"]

        if person_id in sent_set:
            status = "重複"
            i += 1
            print(person_id, status, "剩餘預算", remaining, "成功人數", len(sent_ids))
            continue

        if person["unsubscribed"] == True:
            status = "已退訂"
            i += 1
            print(person_id, status, "剩餘預算", remaining, "成功人數", len(sent_ids))
            continue

        if cost > remaining:
            status = "預算不足"
            i += 1
            print(person_id, status, "剩餘預算", remaining, "成功人數", len(sent_ids))
            continue

        status = "已發送"
        remaining -= cost
        total_spent += cost
        sent_ids.append(person_id)
        sent_set.append(person_id)
        i += 1
        print(person_id, status, "剩餘預算", remaining, "成功人數", len(sent_ids))

    print("成功 ID 清單：", sent_ids)
    print("總花費：", total_spent)
    print("剩餘預算：", remaining)
    print("實際檢查筆數：", checked)
    print("未檢查筆數：", len(candidates) - checked)

# 說明提示：
# C 的成本高於剩餘預算時只能 continue，因為後面可能有免費或較便宜的對象。
# 不可用 remaining > 0 當 while 條件，因為預算為 0 時仍能發送 cost=0 的邀請。
