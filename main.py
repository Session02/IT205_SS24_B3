class MemberCard:
    point_value_vnd = 1000 

    def __init__(self, card_id, name):
        self.card_id = card_id
        self.name = name
        self.__points = 0
        self.__tier = "Standard"

    @property
    def points(self):
        return self.__points

    @property
    def tier(self):
        return self.__tier

    @staticmethod
    def is_valid_card_id(card_id):
        if len(card_id) != 4:
            return False
        if not card_id.startswith("RC"):
            return False
        if not card_id[2:].isdigit():
            return False
        return True

    @classmethod
    def update_point_value(cls, new_value):
        cls.point_value_vnd = new_value

    def earn_points(self, bill_amount):
        points_earned = int(bill_amount // 10000)
        self.__points += points_earned
        
        print(f"\nKhách hàng: {self.name}")
        print(f"Hóa đơn: {bill_amount:,} VNĐ")
        print(f"Số điểm được tích: {points_earned}")
        print(f"Tổng điểm hiện tại: {self.__points}")
        
        if self.__points >= 100 and self.__tier != "VIP":
            self.__tier = "VIP"
            print("\nChúc mừng! Khách hàng đã được nâng hạng lên VIP.")
            
        print(f"Hạng thẻ hiện tại: {self.__tier}")

    def redeem_points(self, points_to_use):
        if points_to_use <= 0:
            print("\nLỗi: Số điểm sử dụng phải lớn hơn 0!")
            return False
            
        if points_to_use > self.__points:
            print("\nKhông thể đổi điểm!")
            print("Số điểm muốn sử dụng vượt quá số điểm hiện có.")
            print(f"Điểm hiện tại của khách: {self.__points}")
            print("Điểm cũ được giữ nguyên:")
            print(f"Số điểm sau giao dịch: {self.__points}")
            return False
            
        discount = points_to_use * MemberCard.point_value_vnd
        self.__points -= points_to_use
        
        print(f"\nĐã trừ {points_to_use} điểm.")
        print(f"Khách hàng được giảm giá {discount:,} VNĐ vào hóa đơn!")
        print(f"Số điểm còn lại: {self.__points}")
        print(f"Hạng thẻ hiện tại: {self.__tier}")
        return True


def find_card(card_id, cards_database):
    for card in cards_database:
        if card.card_id == card_id.strip().upper():
            return card
    return None


def main():
    cards_database = [
        MemberCard("RC01", "Nguyen Van A"),
        MemberCard("RC02", "Tran Thi B")
    ]
    
    cards_database[0].earn_points(1500000) 
    cards_database[1].earn_points(200000)   
    
    while True:
        print("\n===== HỆ THỐNG THẺ THÀNH VIÊN RIKKEI COFFEE =====")
        print("1. Xem danh sách thẻ thành viên")
        print("2. Đăng ký thẻ mới")
        print("3. Khách mua hàng (Tích điểm)")
        print("4. Khách dùng điểm (Đổi ưu đãi)")
        print("5. Cập nhật tỷ giá quy đổi điểm (Hệ thống)")
        print("6. Thoát chương trình")
        print("==================================================")
        
        choice = input("Chọn chức năng (1-6): ").strip()
        
        match choice:
            case "1":
                print("\n--- DANH SÁCH THẺ THÀNH VIÊN ---")
                if not cards_database:
                    print("Hệ thống chưa có thẻ thành viên nào.")
                    continue
                for index, card in enumerate(cards_database, 1):
                    print(f"{index}. Mã: {card.card_id} | Tên: {card.name:<15} | Điểm: {card.points:<5} | Hạng: {card.tier}")
            
            case "2":
                print("\n--- ĐĂNG KÝ THẺ THÀNH VIÊN MỚI ---")
                card_id = input("Nhập mã thẻ: ").strip().upper()
                
                if not MemberCard.is_valid_card_id(card_id):
                    print("Lỗi: Mã thẻ không đúng định dạng (Phải có dạng RCxx, ví dụ: RC01)!")
                    continue
                    
                if find_card(card_id, cards_database) is not None:
                    print("\nMã thẻ đã tồn tại trong hệ thống!")
                    print("Vui lòng kiểm tra lại.")
                    continue
                    
                raw_name = input("Nhập tên khách hàng: ")
                normalized_name = " ".join(raw_name.split()).title()
                
                new_card = MemberCard(card_id, normalized_name)
                cards_database.append(new_card)
                
                print("\nĐăng ký thẻ thành viên thành công!")
                print(f"Mã thẻ: {new_card.card_id}")
                print(f"Tên khách hàng: {new_card.name}")
                print(f"Điểm ban đầu: {new_card.points}")
                print(f"Hạng thẻ: {new_card.tier}")
            
            case "3":
                print("\n--- KHÁCH MUA HÀNG - TÍCH ĐIỂM ---")
                card_id = input("Nhập mã thẻ: ")
                card = find_card(card_id, cards_database)
                
                if card is None:
                    print("Lỗi: Không tìm thấy mã thẻ này trong hệ thống!")
                    continue
                    
                try:
                    bill_amount = float(input("Nhập tổng tiền hóa đơn: "))
                    if bill_amount < 0:
                        print("Lỗi: Số tiền hóa đơn không được âm!")
                        continue
                    card.earn_points(bill_amount)
                except ValueError:
                    print("Lỗi: Vui lòng nhập số tiền hợp lệ!")
            
            case "4":
                print("\n--- KHÁCH DÙNG ĐIỂM - ĐỔI ƯU ĐÃI ---")
                print(f"Tỷ giá hiện tại là: 1 điểm = {MemberCard.point_value_vnd:,} VNĐ")
                card_id = input("Nhập mã thẻ: ")
                card = find_card(card_id, cards_database)
                
                if card is None:
                    print("Lỗi: Không tìm thấy mã thẻ này trong hệ thống!")
                    continue
                    
                try:
                    points_to_use = int(input("Nhập số điểm muốn sử dụng: "))
                    card.redeem_points(points_to_use)
                except ValueError:
                    print("Lỗi: Số điểm sử dụng phải là một số nguyên!")
            
            case "5":
                print("\n--- CẬP NHẬT TỶ GIÁ QUY ĐỔI ĐIỂM ---")
                print(f"Tỷ giá hiện tại: 1 điểm = {MemberCard.point_value_vnd:,} VNĐ")
                try:
                    new_value = int(input("Nhập tỷ giá mới cho 1 điểm: "))
                    if new_value <= 0:
                        print("Lỗi: Tỷ giá phải lớn hơn 0!")
                        continue
                    MemberCard.update_point_value(new_value)
                    print("\nCập nhật tỷ giá thành công!")
                    print(f"Tỷ giá mới: 1 điểm = {MemberCard.point_value_vnd:,} VNĐ")
                except ValueError:
                    print("Lỗi: Tỷ giá phải là một số nguyên!")
            
            case "6":
                print("Cảm ơn bạn đã sử dụng hệ thống thẻ thành viên Rikkei Coffee!")
                break
                
            case _:
                print("Lựa chọn không hợp lệ. Vui lòng nhập lại số từ 1 đến 6.")


if __name__ == "__main__":
    main()