# import os  # noqa: F401

# import s  # noqa: F401

import logging

# def calulator(a, b):
#     ressult = a + b
#     return ressult


# def payment(number_bank: str, money : int):
#     if money <= 0:
#         print('Số tiền không hợp lệ!')
#         return
#     try:
#         raise ConnectionError("lỖI MẤT KẾT NỐI!")
#     except ConnectionError:
#         print('mẤT KẾT NỐI!')
#         return


# payment("MB", 0)


# bảng cưu chương
# for i in range(2, 10):
#     print(f"Bảng cửu chương {i}")
#     for j in range(1, 11):
#         result = i * j
#         print(f"{i} x {j} = {result}")

logging.basicConfig(
    filename="data.log",
    filemode="w",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)
logging.info("Hello")
print("Done")
