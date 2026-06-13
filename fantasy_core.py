import logging

logger = logging.getLogger("fantasy_league")
logger.setLevel(logging.INFO)

if not logger.handlers:
    file_handler = logging.FileHandler("fantasy_league.log", encoding="utf-8")
    file_handler.setLevel(logging.INFO)
    formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

def find_player_by_id(players: list, player_id: str) -> int:
    """
    Tìm kiếm vị trí (index) của tuyển thủ trong danh sách dựa vào mã ID.

    Args:
        players (list): Danh sách các dictionary chứa thông tin tuyển thủ.
        player_id (str): Mã định danh tuyển thủ cần tìm.

    Returns:
        int: Chỉ số index trong danh sách nếu tìm thấy, ngược lại trả về -1.
    """
    normalized_id = player_id.strip().upper()
    for index, player in enumerate(players):
        if player.get("player_id", "").strip().upper() == normalized_id:
            return index
    return -1

def calc_actual_withdrawal(withdraw_amount: int) -> float:
    """
    Tính toán số token thực nhận sau khi khấu trừ 10% phí giao dịch hệ thống.

    Args:
        withdraw_amount (int): Số lượng token người dùng yêu cầu rút.

    Returns:
        float: Số lượng token thực nhận sau khi trừ phí.

    Raises:
        ValueError: Nếu số lượng token yêu cầu rút không phải là số dương.
    """
    if withdraw_amount <= 0:
        raise ValueError("Số lượng token rút phải là số nguyên dương.")
    return withdraw_amount * 0.9

def display_market(players: list) -> None:
    """
    Hiển thị thông tin toàn bộ tuyển thủ trên sàn giao dịch dưới dạng bảng phân cột.

    Args:
        players (list): Danh sách các tuyển thủ hiện tại trên hệ thống.
    """
    logger.info("User viewed the player market.")
    if not players:
        print("Sàn giao dịch hiện chưa có tuyển thủ nào.")
        return

    print("\n--- SÀN GIAO DỊCH TUYỂN THỦ ---")
    print(f"{'ID':<8} | {'Tên tuyển thủ':<15} | {'Giá trị thị trường':<20} | {'Fan Token':<10} | {'Điểm trận':<10} | {'Hệ số':<6} | Trạng thái đầu tư")
    print("-" * 110)
    
    for player in players:
        player_id = player.get("player_id", "T999")
        name = player.get("name", "Unknown")
        market_value = player.get("market_value", 0)
        fan_tokens = player.get("fan_tokens", 0)
        match_points = player.get("match_points", 0)
        form_multiplier = player.get("form_multiplier", 1.0)
        
        if fan_tokens == 0:
            investment_status = "Chưa có người đầu tư"
        elif fan_tokens <= 1000:
            investment_status = "Đang thu hút"
        else:
            investment_status = "Tuyển thủ Hot"
            
        print(f"{player_id:<8} | {name:<15} | {market_value:<20,} | {fan_tokens:<10,} | {match_points:<10,} | {form_multiplier:<6.1f} | {investment_status}")

def invest_tokens(players: list) -> None:
    """
    Xử lý nghiệp vụ đầu tư thêm Fan Token vào một tuyển thủ chuyên nghiệp.

    Args:
        players (list): Danh sách các tuyển thủ hiện tại trên hệ thống.
    """
    print("\n--- ĐẦU TƯ FAN TOKEN ---")
    player_id = input("Nhập mã tuyển thủ: ")
    index = find_player_by_id(players, player_id)
    
    if index == -1:
        print("Không tìm thấy tuyển thủ!")
        logger.warning(f"Invest failed - Player {player_id.strip().upper()} not found")
        return

    player = players[index]
    while True:
        raw_tokens = input("Nhập số token muốn đầu tư: ").strip()
        try:
            tokens = int(raw_tokens)
            if tokens <= 0:
                print("Số token phải là số nguyên dương. Vui lòng nhập lại.")
                continue
            break
        except ValueError:
            print("Số token phải là số nguyên dương. Vui lòng nhập lại.")
            logger.warning("Invalid token input while investing")

    player["fan_tokens"] = player.get("fan_tokens", 0) + tokens
    print(f"\nThành công: Đã đầu tư {tokens} token vào tuyển thủ {player.get('player_id')}.")
    print(f"Số Fan Token hiện tại của {player.get('name')}: {player['fan_tokens']:,}")
    logger.info(f"Invested {tokens} tokens into {player.get('player_id')}")

def withdraw_tokens(players: list) -> None:
    """
    Xử lý nghiệp vụ rút vốn Fan Token khỏi tuyển thủ và tính toán chi phí giao dịch.

    Args:
        players (list): Danh sách các tuyển thủ hiện tại trên hệ thống.
    """
    print("\n--- RÚT VỐN FAN TOKEN ---")
    player_id = input("Nhập mã tuyển thủ: ")
    index = find_player_by_id(players, player_id)
    
    if index == -1:
        print("Không tìm thấy tuyển thủ!")
        logger.warning(f"Withdraw failed - Player {player_id.strip().upper()} not found")
        return

    player = players[index]
    current_tokens = player.get("fan_tokens", 0)
    
    while True:
        raw_tokens = input("Nhập số token muốn rút: ").strip()
        try:
            tokens = int(raw_tokens)
            if tokens <= 0:
                print("Số token phải là số nguyên dương. Vui lòng nhập lại.")
                continue
            if tokens > current_tokens:
                print("Không thể rút. Số token muốn rút vượt quá số Fan Token hiện có.")
                print(f"Fan Token hiện có của {player.get('name')}: {current_tokens:,}")
                logger.warning("Withdraw failed - Amount exceeds current fan tokens")
                return
            break
        except ValueError:
            print("Số token phải là số nguyên dương. Vui lòng nhập lại.")

    actual_received = calc_actual_withdrawal(tokens)
    fee = tokens - actual_received
    
    player["fan_tokens"] = current_tokens - tokens
    
    print(f"\nThành công: Đã rút {tokens} token khỏi tuyển thủ {player.get('player_id')}.")
    print(f"Phí giao dịch 10%: {fee:.1f} token")
    print(f"Số token thực nhận về ví: {actual_received:.1f} token")
    print(f"Fan Token còn lại của {player.get('name')}: {player['fan_tokens']:,}")
    logger.info(f"Withdrawn {tokens} tokens from {player.get('player_id')}. Actual received: {actual_received:.1f}")

def update_form(players: list) -> None:
    """
    Cập nhật hệ số phong độ (Form Multiplier) biến động của tuyển thủ.

    Args:
        players (list): Danh sách các tuyển thủ hiện tại trên hệ thống.
    """
    print("\n--- CẬP NHẬT HỆ SỐ PHONG ĐỘ ---")
    player_id = input("Nhập mã tuyển thủ: ")
    index = find_player_by_id(players, player_id)
    
    if index == -1:
        print("Không tìm thấy tuyển thủ!")
        return

    player = players[index]
    while True:
        raw_multiplier = input("Nhập hệ số phong độ mới (0.5 - 2.5): ").strip()
        try:
            multiplier = float(raw_multiplier)
            if not (0.5 <= multiplier <= 2.5):
                print("Hệ số phong độ chỉ được nằm trong khoảng 0.5 đến 2.5.")
                continue
            break
        except ValueError:
            print("Hệ số phong độ phải là số thực. Vui lòng nhập lại.")

    player["form_multiplier"] = multiplier
    print(f"\nThành công: Đã cập nhật hệ số phong độ cho {player.get('name')}.")
    print(f"Hệ số mới: x{multiplier}")
    logger.info(f"Updated form multiplier for {player.get('player_id')} to {multiplier}")

def calculate_match_points(players: list) -> None:
    """
    Chấm điểm sau trận đấu bằng cách nhân điểm gốc với hệ số phong độ hiện tại.

    Args:
        players (list): Danh sách các tuyển thủ hiện tại trên hệ thống.
    """
    print("\n--- CHẤM ĐIỂM SAU TRẬN ĐẤU ---")
    player_id = input("Nhập mã tuyển thủ: ")
    index = find_player_by_id(players, player_id)
    
    if index == -1:
        print("Không tìm thấy tuyển thủ!")
        return

    player = players[index]
    while True:
        raw_base_points = input("Nhập điểm gốc của trận đấu: ").strip()
        try:
            base_points = int(raw_base_points)
            if base_points < 0:
                print("Điểm gốc phải là số nguyên không âm.")
                continue
            break
        except ValueError:
            print("Điểm gốc phải là số nguyên.")

    multiplier = player.get("form_multiplier", 1.0)
    actual_points = base_points * multiplier
    player["match_points"] = player.get("match_points", 0) + actual_points
    
    print(f"\n>> Tuyển thủ {player.get('name')} nhận được {int(actual_points)} điểm (Hệ số x{multiplier}).")
    print(f"Tổng điểm: {int(player['match_points'])}")
    logger.info(f"Added {actual_points:.1f} match points to {player.get('player_id')}")