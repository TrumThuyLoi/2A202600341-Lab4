import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

# Tải các biến môi trường từ file .env
load_dotenv()

# Khởi tạo instance của model Gemini
# Thư viện sẽ tự động tìm biến GOOGLE_API_KEY trong môi trường
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

# Gửi prompt và in ra nội dung phản hồi
response = llm.invoke("Xin chào Hà Nội?")
print(response.content)