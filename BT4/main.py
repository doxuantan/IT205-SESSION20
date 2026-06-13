import logging

logging.basicConfig(
    filename="roster_app.log",
    filemode="a",
    level=logging.INFO,
    format="[%(asctime)s] - [%(levelname)s] - %(message)s",
)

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


def calculate_actual_pay(player):
    if player["status"] == "Active":
        return player["salary"]
    return player["salary"] * 0.5


def display_roster(roster_list):
    logging.info("Coach viewed the team roster.")

    if len(roster_list) == 0:
        print("Đội hình hiện đang trống.")
        return

    print("\n--- ĐỘI HÌNH RIKKEI ESPORTS ---")

    for player in roster_list:
        try:
            status = player["status"]
        except KeyError:
            status = "Unknown"

        name = player["name"]

        if status == "Benched":
            name += " [DỰ BỊ]"

        print(
            player["player_id"],
            name,
            player["role"],
            player.get("salary", 0),
            status,
        )


def sign_player(roster_list):
    player_id = input("Nhập mã tuyển thủ: ").upper().strip()

    for player in roster_list:
        if player_id == player["player_id"]:
            print("Mã tuyển thủ đã tồn tại.")
            logging.warning(
                f"Failed to sign player - Duplicate player ID {player_id}"
            )
            return

    name = input("Nhập tên: ").title()
    role = input("Nhập vị trí: ").title()

    while True:
        try:
            salary = float(input("Nhập lương: "))

            if salary <= 0:
                print("Lương phải là số dương.")
                continue

            break

        except ValueError:
            print("Lương phải là số.")
            logging.warning("Failed to sign player - Invalid salary input")

    roster_list.append(
        {
            "player_id": player_id,
            "name": name,
            "role": role,
            "salary": salary,
            "status": "Active",
        }
    )

    logging.info(f"Signed new player {name} with salary {salary}")


def update_player_status(roster_list):
    player_id = input("Nhập mã tuyển thủ: ").upper().strip()

    for player in roster_list:
        if player_id == player["player_id"]:
            print("1. Cập nhật lương")
            print("2. Cập nhật trạng thái")

            choice = input("Chọn: ")

            if choice == "1":
                while True:
                    try:
                        new_salary = float(input("Nhập lương mới: "))

                        if new_salary <= 0:
                            print("Lương phải >0")
                            continue

                        old = player["salary"]

                        player["salary"] = new_salary

                        logging.info(
                            f"Updated player {player_id} salary from {old} to {new_salary}"
                        )

                        break

                    except ValueError:
                        print("Sai định dạng.")

            elif choice == "2":
                print("1.Active")
                print("2.Benched")

                choose = input()

                if choose == "1":
                    player["status"] = "Active"
                else:
                    player["status"] = "Benched"

            print("Cập nhật thành công.")
            return

    print("Không tìm thấy tuyển thủ.")

    logging.warning(
        f"Failed to update player - Player ID {player_id} not found"
    )


def generate_payroll_report(roster_list):

    if len(roster_list) == 0:
        print("Đội hình hiện đang trống. Tổng quỹ lương: 0.0")
        return

    total = 0

    for player in roster_list:
        try:
            actual = calculate_actual_pay(player)

            total += actual

            print(player["player_id"], player["name"], actual)

        except KeyError as e:
            print("Lỗi: Một tuyển thủ đang bị thiếu dữ liệu.")

            logging.error(f"Missing key while generating payroll report: {e}")

    print(f"Tổng quỹ lương hàng tháng: {total}")

    logging.info(f"Generated monthly payroll report. Total: {total}")


while True:
    print("\n1.Xem đội hình")
    print("2.Chiêu mộ")
    print("3.Cập nhật")
    print("4.Báo cáo")
    print("5.Thoát")

    choice = input("Chọn: ")

    if choice == "1":
        display_roster(roster)

    elif choice == "2":
        sign_player(roster)

    elif choice == "3":
        update_player_status(roster)

    elif choice == "4":
        generate_payroll_report(roster)

    elif choice == "5":
        logging.info("System closed.")
        break

    else:
        print("Không hợp lệ.")
