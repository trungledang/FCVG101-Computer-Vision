# Tập thuyết trình

16 slide tiếng Anh, lời nói tiếng Việt nằm trong phần Notes của PowerPoint. Thời lượng khoảng 13–16 phút. Khi trình chiếu, mở **Presenter View** để chỉ mình thấy Notes.

Dùng `FCVG101_slides.pptx` khi trình bày (có ảnh thật). Bản `_public` trên GitHub dùng hình vẽ thay ảnh, số liệu giống hệt.

## Câu chuyện trong 30 giây

> Nhóm em tìm ảnh của đúng một sản phẩm trong kho hơn 12 nghìn ảnh. CLIP gốc tìm đúng ngay kết quả đầu khoảng 46 trên 100 lần. Gắn thêm một adapter nhỏ được học thì lên khoảng 56. Điều thú vị là cắt ảnh sát món đồ làm CLIP gốc kém đi nhưng lại giúp adapter, nên phải chọn cách xử lý ảnh cùng với model.

## Chia phần

| Slide | Nội dung | Người nói | Khoảng |
|---|---|---|---|
| 1–3 | Bài toán, thế nào là đúng, chia dữ liệu | Bạn A | 2,5 phút |
| 4–6 | Model, cách học, ba cách chuẩn bị ảnh | Bạn A | 3 phút |
| 7–8 | Cách chấm, cách chọn cấu hình | Bạn B | 2 phút |
| 9–12 | Kết quả, crop, lỗi, so với bài đã công bố | Bạn B | 4 phút |
| 13–15 | Calibration, lọc ảnh, optical flow | Bạn A | 2,5 phút |
| 16 | Kết luận và giới hạn | Bạn B | 1 phút |

Tập xong thì đổi vai. Thầy có thể hỏi bất kỳ ai về bất kỳ phần nào.

## Cách tập

1. Mỗi slide chỉ nhớ **tiêu đề**. Tiêu đề chính là câu kết luận.
2. Nhìn hình, tự nói bằng lời của mình. Quên thì mới đọc Notes.
3. Nhờ bạn hỏi 5 câu bên dưới, trả lời trong 20 giây mỗi câu.

## Câu dễ bị hỏi

**1. Đầu vào và đầu ra là gì?** Vào một ảnh. Ra danh sách ảnh trong kho, ảnh giống nhất đứng đầu. Không phải tên loại áo.

**2. Thế nào là tìm đúng?** Cùng mã sản phẩm. Trông giống mà khác mã vẫn là sai. Khác màu mà cùng mã vẫn là đúng.

**3. Vì sao chia theo sản phẩm?** Để điểm đo được khả năng tìm món đồ chưa từng học. Chia theo ảnh thì điểm sẽ cao giả.

**4. Nhóm tự train cái gì?** Adapter 131.072 trọng số. CLIP là model có sẵn, giữ nguyên. Nhóm không nhận là tự train CLIP.

**5. Adapter khác gì CLIP?** CLIP đọc ảnh ra 512 số. Adapter chỉnh lại 512 số đó cho hợp việc phân biệt từng món đồ, rồi trộn 20% bản chỉnh với 80% bản gốc.

**6. ArcFace làm gì?** Lúc học, nó đặt cho mỗi sản phẩm một điểm hẹn, kéo ảnh về đúng điểm và đẩy ra xa điểm khác. Học xong thì bỏ.

**7. Sản phẩm mới chưa học sao vẫn tìm được?** Vì lúc tìm, máy so ảnh với ảnh, không cần điểm hẹn. Thêm món mới vào kho chỉ cần tính 512 số cho ảnh của nó.

**8. Recall@1 và Recall@10 khác gì?** Recall@1: kết quả đầu tiên phải đúng. Recall@10: chỉ cần một ảnh đúng trong 10 kết quả đầu.

**9. Vì sao crop giúp adapter mà lại hại CLIP gốc?** Kết quả đo: CLIP gốc giảm 1,8 điểm, adapter tăng 2,7 điểm. Nguyên nhân thì nhóm chưa chứng minh. Một khả năng là CLIP quen ảnh có bối cảnh, còn adapter được học lại trên ảnh đã cắt.

**10. Augmentation có giúp không?** Chưa kết luận được. Ba lượt học ra 52,9; 53,1; 59,1. Trung bình cao hơn ảnh nguyên, nhưng chỉ nhờ một lượt. Muốn biết chắc phải học thêm nhiều seed.

**11. Khoảng 95% nghĩa là gì?** Bốc lại các sản phẩm test 2.000 lần rồi tính lại chênh lệch, 95% các lần nằm trong khoảng đó. Nó cho biết kết quả có phụ thuộc nhiều vào nhóm sản phẩm được chọn không, nhưng **không** tính dao động giữa các lượt học. Vì vậy phải xem thêm điểm từng seed.

**12. Có bằng các bài báo mới không?** Không. Các hệ thống mạnh đạt khoảng 90–95%, vì họ học lại cả model. Mục tiêu của nhóm là hiểu tác động của từng lựa chọn.

**13. Có hơn bài DeepFashion 2016 không?** Không so được, vì bài đó dùng phiên bản dữ liệu khác. Nhóm chỉ ghi như mốc lịch sử.

**14. Sao không dùng LoRA?** Bản trước nhóm có thử, điểm cao hơn (88,8%). Bản này tập trung vào xử lý ảnh và adapter để so sánh gọn và giải thích được kỹ. Report có ghi rõ điều này.

**15. Vì sao làm mượt ảnh mà PSNR lại giảm?** Vải có nhiều hoa văn, làm mượt xóa mất hoa văn nhiều hơn xóa nhiễu. Ảnh phẳng thì có thể ngược lại.

**16. Sai số calibration 0,41 pixel là gì?** Độ lệch giữa góc ô cờ đo được và góc mà camera ước lượng dự đoán, tính trên chính các ảnh đã dùng.

**17. Optical flow có đúng không?** Không có đáp án chuẩn để chấm. Nhóm chỉ kiểm rằng kéo ảnh theo chuyển động thì chênh lệch giảm từ 25,5 xuống 10,2.

**18. AI giúp tới đâu?** AI hỗ trợ viết và kiểm tra code, report, slide. Nhóm chịu trách nhiệm hiểu và giải thích từng phần.

## Khi không biết

Nói thẳng: "Nhóm em chưa đo điều đó", rồi nêu cách sẽ đo. Đừng đoán số.
