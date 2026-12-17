# Nhà hàng Thủy Tạ · Mô phỏng nhiều đầu bếp

Chạy bằng Python 3.7 trở lên, chỉ dùng thư viện chuẩn.

```sh
python3 restaurant.py
```

Nhấn Enter ở cả hai câu hỏi để dùng 3 đầu bếp và 10 món. Có thể chọn 1–100 đầu bếp và 10–20 món. Chương trình yêu cầu nhập lại nếu giá trị vượt giới hạn hoặc sai kiểu.

## Trình bày trước lớp

Mở **Thuy-Ta.pptx**. Để chạy lại thực đơn trong slide, dùng lệnh dưới đây rồi nhập số đầu bếp lần lượt là 1, 3 hoặc 12 và chọn 10 món.

```sh
python3 restaurant.py --seed 42
```

Seed cố định thời gian dự kiến của từng món. Việc phân công và thời gian đo được có thể thay đổi theo lịch chạy của hệ điều hành.

| Đầu bếp | Số món | Thời gian cả ca trong lần thử | Số bếp nhận 0 món |
|---:|---:|---:|---:|
| 1 | 10 | 23,003 giây | 0 |
| 3 | 10 | 10,002 giây | 0 |
| 12 | 10 | 5,004 giây | 2 |

Cả ba nhật ký đều có đúng một bản ghi cho từng mã từ M01 đến M10. Với đầu vào lần lượt là `abc`, `0`, `25` cho số bếp và `9`, `21`, `20` cho số món, chương trình yêu cầu nhập lại bốn lần rồi hoàn thành đủ 20 món.

## Cách đọc kết quả

Hàng đợi FIFO giao món theo thứ tự thực đơn. Khi một đầu bếp nhận món, thao tác lấy đồng thời xóa món khỏi hàng. Mỗi đầu bếp ghi thời điểm bắt đầu và kết thúc, dùng bộ đếm đơn điệu để đo thời gian nấu, rồi thêm kết quả dưới khóa. Thời gian ngủ nằm ngoài vùng khóa. Nhật ký trên màn hình nhóm các món theo đầu bếp. Bảng cuối cộng thời gian nấu của từng người. Thời gian cả ca tính từ lúc bắt đầu khởi động các luồng đến khi chờ xong tất cả các luồng.
