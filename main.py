import json

DATA_FILE = "data.json"

def load_data():
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except:
        return []

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f)

def add_record(record_type):
    amount = float(input("金额: "))
    category = input("类别: ")

    data = load_data()
    data.append({
        "type": record_type,
        "amount": amount,
        "category": category
    })

    save_data(data)
    print("添加成功")

def view_records():
    data = load_data()
    for record in data:
        print(record)

def main():
    while True:
        print("\n1. 添加收入")
        print("2. 添加支出")
        print("3. 查看账单")
        print("4. 退出")

        choice = input("请选择: ")

        if choice == "1":
            add_record("income")
        elif choice == "2":
            add_record("expense")
        elif choice == "3":
            view_records()
        elif choice == "4":
            break
        else:
            print("无效输入")

if __name__ == "__main__":
    main()