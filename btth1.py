raw_logs = []
processed_logs = []

def clean_logs(log_string):
    table = str.maketrans("", "", "!@#$")

    cleaned = log_string.translate(table)

    logs = [log.strip() for log in cleaned.split(";") if log.strip()]

    return logs

def filter_logs():
    global processed_logs

    processed_logs = [
        log
        for log in raw_logs
        if "ERROR" in log.upper() or "CRITICAL" in log.upper()
    ]

    print("\n--- LỌC CẢNH BÁO ---")

    if processed_logs:
        print(f"Tìm thấy {len(processed_logs)} cảnh báo nguy hiểm:")
        for log in processed_logs:
            print("-", log)
    else:
        print("Không tìm thấy cảnh báo nguy hiểm.")

def mask_ip():
    masked_logs = []

    for log in processed_logs:

        words = log.split()

        new_words = []

        for word in words:

            if "." in word:

                parts = word.split(".")

                if len(parts) == 4:
                    word = ".".join(parts[:2] + ["*", "*"])

            new_words.append(word)

        masked_logs.append(" ".join(new_words))

    return masked_logs

def display_menu():
    print("\n============= SECURITY LOG ANALYZER =============")
    print("1. Nhập và làm sạch dữ liệu Log thô")
    print("2. Lọc các Log cảnh báo mức độ cao (ERROR/CRITICAL)")
    print("3. Mã hóa địa chỉ IP (Masking)")
    print("4. Đóng hệ thống")
    print("=================================================")

def main():
    global raw_logs

    while True:

        display_menu()

        choice = input("Chọn chức năng (1-4): ")

        match choice:

            case "1":

                print("\n--- NẠP DỮ LIỆU LOG ---")

                log_input = input(
                    "Nhập chuỗi log thô (cách nhau bởi dấu ;): "
                )

                raw_logs = clean_logs(log_input)

                print(
                    f"Đã làm sạch và lưu {len(raw_logs)} dòng log vào hệ thống."
                )

            case "2":

                if not raw_logs:
                    print(
                        "Chưa có dữ liệu log, vui lòng thực hiện chức năng 1"
                    )
                else:
                    filter_logs()

            case "3":

                if not raw_logs:
                    print(
                        "Chưa có dữ liệu log, vui lòng thực hiện chức năng 1"
                    )
                else:

                    print("\n--- MÃ HÓA IP ---")

                    result = mask_ip()

                    print("Báo cáo log an toàn:")

                    if result:
                        for index, log in enumerate(result, start=1):
                            print(f"{index}. {log}")
                    else:
                        print("Không có log nguy hiểm để hiển thị.")

            case "4":
                print("\nĐóng hệ thống!")
                break

            case _:
                print("Lựa chọn không hợp lệ.")

main()