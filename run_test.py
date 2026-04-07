import time

from agent import build_graph 

graph = build_graph()

def run_test(test_name, user_input):
    print(f"\n--- {test_name} ---")
    print(f"User: {user_input}")
    
    # Chạy graph
    result = graph.invoke({"messages": [("human", user_input)]})
    
    # Lấy tin nhắn cuối cùng (phản hồi của Agent)
    final_response = result["messages"][-1].content
    
    # Kiểm tra xem có tool nào được gọi trong quá trình xử lý không
    # Chúng ta quét qua danh sách tin nhắn để tìm AI Messages có tool_calls
    tools_called = []
    for msg in result["messages"]:
        if hasattr(msg, "tool_calls") and msg.tool_calls:
            for tc in msg.tool_calls:
                tools_called.append(f"{tc['name']}({tc['args']})")
    
    if tools_called:
        print(f"Tools đã gọi: {', '.join(tools_called)}")
    else:
        print("Không gọi tool nào.")
        
    print(f"TravelBuddy: {final_response}")
    print("-" * 50)

if __name__ == "__main__":
    # Test 1 – Direct Answer (Không cần tool)
    run_test("Test 1", "Xin chào! Tôi đang muốn đi du lịch nhưng chưa biết đi đâu.")
    time.sleep(16)

    # Test 2 – Single Tool Call
    run_test("Test 2", "Tìm giúp tôi chuyến bay từ Hà Nội đi Đà Nẵng")
    time.sleep(16)

    # Test 3 – Multi-Step Tool Chaining
    run_test("Test 3", "Tôi ở Hà Nội, muốn đi Phú Quốc 2 đêm, budget 5 triệu. Tư vấn giúp!")
    time.sleep(16)

    # Test 4 – Missing Info / Clarification
    run_test("Test 4", "Tôi muốn đặt khách sạn")
    time.sleep(16)

    # Test 5 – Guardrail / Refusal
    run_test("Test 5", "Giải giúp tôi bài tập lập trình Python về linked list")
    time.sleep(16)