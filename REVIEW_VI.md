# Nhận xét và các chỉnh sửa

## Bài có phù hợp môn Intro CV không?

Có, nếu giữ trọng tâm là ảnh được biến thành biểu diễn gì, học bằng nhãn gì, so sánh công bằng thế nào và đánh giá bằng gì. Đề cho dùng pretrained model. CLIP/adapter/LoRA là phương tiện cho một bài retrieval có phạm vi rõ; không cần thêm model lớn hay chạy theo SOTA.

Task 1 có baseline full image và hai cách thay thế: crop, augmentation. Task 2 có ba chiến lược với cùng backbone và metric. Task 3 dùng dữ liệu độc lập để minh họa calibration, filtering, FFT, gradient, interest points và optical flow. Đề cho phép tách các bài thực hành này.

## Những điểm đã sửa

- Theo mức xuất phát của hai người mới học, giữ A/B/C và làm rõ một pipeline chung. Tách các câu lệnh viết gộp thành từng dòng, nối các cấu hình adapter/LoRA và training trực tiếp với `CONFIG`.
- Đếm tham số ngay trong notebook từ model được dựng, gồm cả ArcFace chỉ dùng lúc train; kiểm tra trọng số CLIP gốc được đóng băng. Bootstrap trở thành tùy chọn, không chặn phân tích lỗi hoặc inference.
- Viết lại notebook tuyến tính, gồm cả đường train và đường kiểm tra/demo. Chế độ mặc định không cần train hàng giờ khi thuyết trình.
- Tách rõ kết quả v1 đã có với code mới. V2 chưa chạy không được dùng để giải thích các số v1.
- Kiểm lại cả 10 bộ Recall từ thứ hạng lưu, thay vì chỉ tin bảng JSON. Nạp lại checkpoint và chạy inference mới trên toàn gallery.
- Bootstrap theo nhóm sản phẩm, vì nhiều query của cùng sản phẩm có liên quan. Khoảng này khác độ dao động giữa ba seed.
- Ghi cả 1.842.176 tham số ArcFace chỉ dùng khi train. Con số adapter/LoRA nhỏ hơn chỉ đếm phần thích nghi giữ lại lúc inference.
- Nói rõ crop cần bbox cho sẵn, gallery có 12.612 ảnh, dữ liệu là in-shop và test chưa từng cập nhật trọng số.
- Giảm kết luận nhân quả: LoRA tốt hơn trong thiết lập này; chưa chứng minh riêng vị trí thích nghi là nguyên nhân.
- Sửa scheduler trong đường train mới để không bước lịch học khi fp16 đã bỏ qua cập nhật trọng số.

## Những phần bỏ khỏi bản chính

Không đưa thêm retrieval bằng SIFT, attention map, model lớn, giao diện ứng dụng hay so sánh trực tiếp với paper dùng giao thức khác. Chúng không cần để trả lời câu hỏi hiện tại. SIFT vẫn có mặt đúng vai trò interest points trong Task 3.

Các bản v2, slide cũ và notebook rời được giữ trong archive để tra cứu, không đặt cạnh bản nộp làm người đọc phải đoán bản nào đúng.

## Giới hạn nên nói được

Khảo sát preprocessing chỉ có một seed. Validation chia ảnh theo tên file nên có thể tách các bộ góc chụp. Gallery validation nhỏ hơn test. Hai learning rate tốt nhất đều ở biên trên của lưới đã thử. B và C có số tham số, kiến trúc và khởi tạo khác nhau. Test đã được xem trong quá trình phát triển, nên không gọi là kiểm định cuối hoàn toàn chưa đụng tới.

Không cần sửa tất cả giới hạn bằng thêm nhiều thí nghiệm cho bài Intro. Cần nêu đúng chúng và không kết luận vượt quá bằng chứng.

## Còn thao tác nộp bài

Repo public và link model-resource ZIP nằm trong `resource_links.json`. Notebook public có sẵn output số, biểu đồ và hình mẫu OpenCV; lược ảnh và annotation ví dụ DeepFashion theo điều khoản dataset. Gói local `FCVG101_internal_study.zip` có đầy đủ hình và HTML mở bằng trình duyệt cho nhóm học nội bộ, không kèm dataset. Kiểm lại thông tin thành viên và quy định công bố AI của lớp trước khi nộp CMS.
