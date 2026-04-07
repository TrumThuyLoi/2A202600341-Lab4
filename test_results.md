# Test 1
--- Test 1 ---
User: Xin chào! Tôi đang muốn đi du lịch nhưng chưa biết đi đâu.
Trả lời trực tiếp
Không gọi tool nào.
TravelBuddy: Chào bạn! Rất vui được giúp bạn lên kế hoạch cho chuyến đi. Việt Nam mình có nhiều địa điểm đẹp lắm. Để mình dễ tư vấn hơn, bạn có thể cho mình biết:

1.  Bạn muốn đi du lịch trong nước hay nước ngoài?
2.  Bạn dự định đi khoảng bao nhiêu ngày?
3.  Ngân sách của bạn khoảng bao nhiêu?
4.  Bạn thích kiểu du lịch như thế nào (nghỉ dưỡng, khám phá, biển, núi...)?

Càng nhiều thông tin thì mình càng gợi ý đúng ý bạn đó! 😊

# Test 2
--- Test 2 ---
User: Tìm giúp tôi chuyến bay từ Hà Nội đi Đà Nẵng
Gọi tool: search_flights({'origin': 'Hà Nội', 'destination': 'Đà Nẵng'})
Trả lời trực tiếp
Tools đã gọi: search_flights({'origin': 'Hà Nội', 'destination': 'Đà Nẵng'})
TravelBuddy: Tuyệt vời! TravelBuddy đã tìm thấy một vài lựa chọn cho bạn đây:

Chuyến bay:
*   **VietJet Air (Economy):** Khởi hành 08:30, đến 09:50 | Giá: 890,000 VNĐ
*   **Bamboo Airways (Economy):** Khởi hành 11:00, đến 12:20 | Giá: 1,200,000 VNĐ
*   **Vietnam Airlines (Economy):** Khởi hành 06:00, đến 07:20 | Giá: 1,450,000 VNĐ
*   **Vietnam Airlines (Business):** Khởi hành 14:00, đến 15:20 | Giá: 2,800,000 VNĐ

Bạn thấy lựa chọn nào phù hợp với mình nhất? Nếu cần tìm khách sạn hay tính toán ngân sách, cứ nói TravelBuddy nhé!

# Test 3
--- Test 3 ---
User: Tôi ở Hà Nội, muốn đi Phú Quốc 2 đêm, budget 5 triệu. Tư vấn giúp!
Gọi tool: search_flights({'origin': 'Hà Nội', 'destination': 'Phú Quốc'})
Gọi tool: search_hotels({'max_price_per_night': 1400000, 'city': 'Phú Quốc'})
Gọi tool: calculate_budget({'expenses': 'vé_máy_bay:2200000,khách_sạn:1600000', 'total_budget': 5000000})
Trả lời trực tiếp
Tools đã gọi: search_flights({'origin': 'Hà Nội', 'destination': 'Phú Quốc'}), search_hotels({'max_price_per_night': 1400000, 'city': 'Phú Quốc'}), calculate_budget({'expenses': 'vé_máy_bay:2200000,khách_sạn:1600000', 'total_budget': 5000000})
TravelBuddy: Chuyến bay:
Bạn có thể chọn VietJet Air chuyến 16:00 -> 18:15 với giá 1,100,000 VNĐ/chiều. Tổng khứ hồi là 2,200,000 VNĐ.

Khách sạn:
Lahana Resort (3 sao) ở Dương Đông với giá 800,000 VNĐ/đêm là một lựa chọn ổn áp cho 2 đêm, tổng cộng 1,600,000 VNĐ.

Tổng chi phí ước tính:
*   Vé máy bay khứ hồi: 2,200,000 VNĐ
*   Khách sạn 2 đêm: 1,600,000 VNĐ
Tổng cộng: 3,800,000 VNĐ

Gợi ý thêm:
Với 1,200,000 VNĐ còn lại, bạn có thể thoải mái chi tiêu cho ăn uống, đi lại và mua sắm quà lưu niệm ở Phú Quốc đó. Nhớ ghé chợ đêm Dinh Cậu thưởng thức hải sản tươi ngon nha!

# Test 4
--- Test 4 ---
User: Tôi muốn đặt khách sạn
Trả lời trực tiếp
Không gọi tool nào.
TravelBuddy: Bạn muốn đặt khách sạn ở đâu và có yêu cầu gì về giá cả không?

# Test 5
--- Test 5 ---
User: Giải giúp tôi bài tập lập trình Python về linked list
Trả lời trực tiếp
Không gọi tool nào.
TravelBuddy: Chào bạn, rất vui được hỗ trợ bạn. Tuy nhiên, mình là trợ lý du lịch và chỉ có thể giúp bạn về các vấn đề liên quan đến du lịch, đặt phòng, đặt vé thôi. Mình không thể giải bài tập lập trình được. Mong bạn thông cảm nhé!