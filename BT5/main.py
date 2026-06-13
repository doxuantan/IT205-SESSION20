import logging

logging.basicConfig(
    filename="fantasy_league.log",
    filemode="a",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)

players = [
    {
        "player_id": "T101",
        "name": "Faker",
        "market_value": 5000,
        "fan_tokens": 1500,
        "match_points": 0,
        "form_multiplier": 1.0,
    },
    {
        "player_id": "GEN01",
        "name": "Chovy",
        "market_value": 4800,
        "fan_tokens": 800,
        "match_points": 500,
        "form_multiplier": 1.2,
    },
    {
        "player_id": "DRX01",
        "name": "Deft",
        "market_value": 3000,
        "fan_tokens": 0,
        "match_points": 0,
        "form_multiplier": 0.8,
    },
]


def find_player_by_id(players: list, player_id: str) -> int:
    for i in range(len(players)):
        if players[i]["player_id"] == player_id:
            return i
    return -1


def calc_actual_withdrawal(withdraw_amount):
    if withdraw_amount < 0:
        raise ValueError

    return withdraw_amount * 0.9


def display_market(players: list) -> None:

    logging.info("User viewed the player market.")

    if len(players) == 0:
        print("Sàn giao dịch hiện chưa có tuyển thủ nào.")
        return

    for player in players:
        fan_tokens = player.get("fan_tokens", 0)

        if fan_tokens == 0:
            status = "Chưa có người đầu tư"
        elif fan_tokens <= 1000:
            status = "Đang thu hút"
        else:
            status = "Tuyển thủ Hot"

        print(
            player.get("player_id", "Unknown"),
            player.get("name", "Unknown"),
            player.get("market_value", 0),
            fan_tokens,
            player.get("match_points", 0),
            player.get("form_multiplier", 1.0),
            status,
        )


def invest_tokens(players: list) -> None:

    player_id = input("Nhập mã tuyển thủ: ").upper().strip()

    index = find_player_by_id(players, player_id)

    if index == -1:
        print("Không tìm thấy tuyển thủ!")

        logging.warning(f"Invest failed - Player {player_id} not found")
        return

    while True:
        try:
            token = int(input("Nhập token: "))

            if token <= 0:
                print("Số token phải là số nguyên dương.")
                continue

            players[index]["fan_tokens"] += token

            print("Đầu tư thành công.")

            logging.info(f"Invested {token} tokens into {player_id}")

            break

        except ValueError:
            print("Số token phải là số nguyên dương.")

            logging.warning("Invalid token input while investing")


def withdraw_tokens(players: list) -> None:

    player_id = input("Nhập mã: ").upper().strip()

    index = find_player_by_id(players, player_id)

    if index == -1:
        return

    amount = int(input("Nhập token muốn rút: "))

    if amount > players[index]["fan_tokens"]:
        print("Không thể rút.")

        logging.warning("Withdraw failed - Amount exceeds current fan tokens")

        return

    players[index]["fan_tokens"] -= amount

    actual = calc_actual_withdrawal(amount)

    print(f"Nhận về: {actual}")

    logging.info(
        f"Withdrawn {amount} tokens from {player_id}. Actual received: {actual}"
    )


def update_form(players: list):

    player_id = input("Nhập mã: ").upper().strip()

    index = find_player_by_id(players, player_id)

    if index == -1:
        return

    while True:
        try:
            value = float(input("Nhập hệ số: "))

            if value < 0.5 or value > 2.5:
                print("Hệ số ngoài giới hạn.")
                continue

            players[index]["form_multiplier"] = value

            logging.info(f"Updated form multiplier for {player_id} to {value}")

            break

        except ValueError:
            print("Sai định dạng.")


def calculate_match_points(players: list):

    player_id = input("Nhập mã: ").upper().strip()

    index = find_player_by_id(players, player_id)

    if index == -1:
        print("Không tìm thấy tuyển thủ!")
        return

    try:
        base = int(input("Điểm gốc: "))

        point = base * players[index]["form_multiplier"]

        players[index]["match_points"] += point

        print(f"Tổng điểm: {players[index]['match_points']}")

        logging.info(f"Added {point} match points to {player_id}")

    except ValueError:
        print("Sai dữ liệu.")


if __name__ == "__main__":
    while True:
        print("\n1.Xem")
        print("2.Đầu tư")
        print("3.Rút")
        print("4.Cập nhật hệ số")
        print("5.Chấm điểm")
        print("6.Thoát")

        choice = input("Chọn: ")

        if choice == "1":
            display_market(players)

        elif choice == "2":
            invest_tokens(players)

        elif choice == "3":
            withdraw_tokens(players)

        elif choice == "4":
            update_form(players)

        elif choice == "5":
            calculate_match_points(players)

        elif choice == "6":
            logging.info("Fantasy system closed.")

            print("Đóng hệ thống.")

            break

        else:
            print("Không hợp lệ.")
