import sys
import logging
from fantasy_core import display_market, invest_tokens, withdraw_tokens, update_form, calculate_match_points

logger = logging.getLogger("fantasy_league")

def main():
    players = [
        {
            "player_id": "T101",
            "name": "Faker",
            "market_value": 5000,
            "fan_tokens": 1500,
            "match_points": 0,
            "form_multiplier": 1.0
        },
        {
            "player_id": "GEN01",
            "name": "Chovy",
            "market_value": 4800,
            "fan_tokens": 800,
            "match_points": 500,
            "form_multiplier": 1.2
        },
        {
            "player_id": "DRX01",
            "name": "Deft",
            "market_value": 3000,
            "fan_tokens": 0,
            "match_points": 0,
            "form_multiplier": 0.8
        }
    ]

    while True:
        print("\n===== HỆ THỐNG RIKKEI ESPORTS FANTASY =====")
        print("1. Xem Sàn Giao Dịch Tuyển Thủ")
        print("2. Đầu tư Fan Token")
        print("3. Rút vốn (Hoàn trả Token)")
        print("4. Biến động phong độ (Cập nhật hệ số)")
        print("5. Chấm điểm sau trận đấu")
        print("6. Thoát hệ thống")
        print("==================================================")
        
        choice = input("Chọn chức năng (1-6): ").strip()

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
            print("Đóng hệ thống Rikkei Esports Fantasy.")
            logger.info("System shutting down. Program terminated.")
            sys.exit(0)
        else:
            print("Lựa chọn không hợp lệ. Vui lòng nhập từ 1 đến 6.")
            logger.warning("Invalid menu choice selected.")

if __name__ == "__main__":
    main()