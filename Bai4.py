import logging
import os

roster = [
    {
        "player_id": "P01",
        "name": "Faker",
        "role": "Mid Lane",
        "salary": 5000.0,
        "status": "Active",
    },
    {
        "player_id": "P02",
        "name": "Oner",
        "role": "Jungle",
        "salary": 3500.0,
        "status": "Active",
    },
    {
        "player_id": "P03",
        "name": "Ruler",
        "role": "ADC",
        "salary": 6000.0,
        "status": "Benched",
    },
]

logging.basicConfig(
    filename="roster_app.log",
    filemode="a",
    format="[%(asctime)s] - [%(levelname)s] - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    level=logging.INFO,
)


def calculate_actual_pay(player_dict):
    salary = float(player_dict["salary"])
    status = player_dict.get("status", "Active")

    if status == "Benched":
        return salary * 0.5
    return salary


def display_roster(roster_list):
    logging.info("Coach viewed the team roster.")

    if not roster_list:
        print("Đội hình hiện đang trống.")
        return

    print("--- ĐỘI HÌNH RIKKEI ESPORTS ---")
    print(
        f"{'ID':<8} | {'Tên tuyển thủ':<20} | {'Vị trí':<15} | {'Lương':<12} | Trạng thái"
    )
    print("-" * 80)

    for player in roster_list:
        try:
            player_id = player["player_id"].upper()
            name = player["name"]
            role = player["role"]
            salary = float(player["salary"])
            status = player.get("status", "Unknown")

            display_name = name
            if status == "Benched":
                display_name = f"{name} [DỰ BỊ]"

            print(
                f"{player_id:<8} | {display_name:<20} | {role:<15} | {salary:,.1f}      | {status}"
            )
        except KeyError as e:
            logging.error(f"Missing key while displaying roster: {e}")
            print(f"[Lỗi dữ liệu]: Tuyển thủ thiếu trường thông tin {e}")


def sign_player(roster_list):
    print("--- CHIÊU MỘ TUYỂN THỦ MỚI ---")
    player_id = input("Nhập mã tuyển thủ: ").strip().upper()

    if not player_id:
        print("Mã tuyển thủ không được để trống.")
        return

    for player in roster_list:
        if player.get("player_id", "").upper() == player_id:
            print(f"Lỗi: Mã tuyển thủ {player_id} đã tồn tại.")
            logging.warning(
                f"Failed to sign player - Duplicate player ID {player_id}"
            )
            return

    name = input("Nhập tên tuyển thủ: ").strip()
    role = input("Nhập vị trí thi đấu: ").strip()

    while True:
        try:
            salary_input = input("Nhập mức lương hàng tháng: ").strip()
            salary = float(salary_input)
            if salary <= 0:
                print("Lương phải là số dương. Vui lòng nhập lại.")
                continue
            break
        except ValueError:
            print("Lương phải là số. Vui lòng nhập lại.")
            logging.warning("Failed to sign player - Invalid salary input")

    new_player = {
        "player_id": player_id,
        "name": name,
        "role": role,
        "salary": salary,
        "status": "Active",
    }
    roster_list.append(new_player)
    print(f"Thành công: Đã chiêu mộ tuyển thủ {name}.")
    logging.info(f"Signed new player {name} with salary {salary:.1f}")


def update_player_status(roster_list):
    print("--- CẬP NHẬT LƯƠNG & TRẠNG THÁI THI ĐẤU ---")
    player_id = input("Nhập mã tuyển thủ cần cập nhật: ").strip().upper()

    target_player = None
    for player in roster_list:
        if player.get("player_id", "").upper() == player_id:
            target_player = player
            break

    if not target_player:
        print(f"Không tìm thấy tuyển thủ mang mã {player_id}.")
        logging.warning(
            f"Failed to update player - Player ID {player_id} not found"
        )
        return

    print(f"Tuyển thủ: {target_player['name']}")
    print(f"Vị trí: {target_player['role']}")
    print(f"Lương hiện tại: {target_player['salary']:,.1f}")
    print(f"Trạng thái hiện tại: {target_player.get('status', 'Unknown')}")

    print("Bạn muốn cập nhật:")
    print("1. Cập nhật lương")
    print("2. Cập nhật trạng thái thi đấu")
    choice = input("Chọn chức năng cập nhật (1-2): ").strip()

    if choice == "1":
        while True:
            try:
                new_salary_input = input("Nhập mức lương mới: ").strip()
                new_salary = float(new_salary_input)
                if new_salary <= 0:
                    print("Lương phải là số dương. Vui lòng nhập lại.")
                    logging.error(
                        f"Negative or zero salary input detected: {new_salary}"
                    )
                    continue
                old_salary = target_player["salary"]
                target_player["salary"] = new_salary
                print(
                    f"Thành công: Đã cập nhật lương cho tuyển thủ {player_id}."
                )
                logging.info(
                    f"Updated player {player_id} salary from {old_salary} to {new_salary}"
                )
                break
            except ValueError:
                print("Lương phải là số. Vui lòng nhập lại.")

    elif choice == "2":
        print("Chọn trạng thái mới:")
        print("1. Active")
        print("2. Benched")
        status_choice = input("Nhập lựa chọn trạng thái (1-2): ").strip()

        if status_choice == "1":
            target_player["status"] = "Active"
        elif status_choice == "2":
            target_player["status"] = "Benched"
        else:
            print("Lựa chọn không hợp lệ.")
            return

        print(f"Thành công: Đã cập nhật trạng thái cho tuyển thủ {player_id}.")
        logging.info(
            f"Updated player {player_id} status to {target_player['status']}"
        )


def generate_payroll_report(roster_list):
    print("--- BÁO CÁO QUỸ LƯƠNG HÀNG THÁNG ---")

    if not roster_list:
        print("Đội hình hiện đang trống. Tổng quỹ lương: 0.0")
        return

    print(
        f"{'ID':<8} | {'Tên tuyển thủ':<15} | {'Trạng thái':<10} | {'Lương gốc':<12} | Lương thực nhận"
    )
    print("-" * 80)

    total_payroll = 0.0
    has_error = False

    for player in roster_list:
        try:
            player_id = player["player_id"].upper()
            name = player["name"]
            status = player.get("status", "Active")
            original_salary = float(player["salary"])

            actual_pay = calculate_actual_pay(player)
            total_payroll += actual_pay

            print(
                f"{player_id:<8} | {name:<15} | {status:<10} | {original_salary:,.1f}      | {actual_pay:,.1f}"
            )
        except KeyError as e:
            logging.error(f"Missing key while generating payroll report: {e}")
            has_error = True
            break

    if has_error:
        print("Lỗi: Một tuyển thủ đang bị thiếu dữ liệu.")
        print("-" * 80)
        print("Tổng quỹ lương hàng tháng: 0.0")
    else:
        print("-" * 80)
        print(f"Tổng quỹ lương hàng tháng: {total_payroll:,.1f}")
        logging.info(f"Generated monthly payroll report. Total: {total_payroll}")

while True:
        print("===== HỆ THỐNG QUẢN LÝ ĐỘI HÌNH RIKKEI ESPORTS =====")
        print("1. Xem đội hình thi đấu hiện tại")
        print("2. Chiêu mộ tuyển thủ mới")
        print("3. Cập nhật lương & Trạng thái thi đấu")
        print("4. Báo cáo quỹ lương hàng tháng")
        print("5. Thoát hệ thống")
        print("==================================================")

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            display_roster(roster)
        elif choice == "2":
            sign_player(roster)
        elif choice == "3":
            update_player_status(roster)
        elif choice == "4":
            generate_payroll_report(roster)
        elif choice == "5":
            print("Hệ thống đang đóng. Tạm biệt!")
            logging.info("Team Roster Management System closed safely.")
            break
        else:
            print("Lựa chọn không hợp lệ! Vui lòng chọn từ 1 đến 5.")
            logging.warning(f"Invalid menu choice selected: '{choice}'")