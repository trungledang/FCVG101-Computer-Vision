# Tập trình bày để hiểu, không học thuộc bài

Slide bằng tiếng Anh, speaker notes trong PowerPoint bằng tiếng Việt. Bản hoàn thiện có **14 slide, tính cả bìa và kết luận**, phù hợp khoảng 14–16 phút. Không có slide hỏi–đáp hay phần backup. Khi tập nói, mở Notes trong PowerPoint; khi trình chiếu, dùng Presenter View để xem ghi chú trên màn hình riêng.

Trên GitHub có `FCVG101_slides_public.pptx` và bản PDF để đọc ngay. Các ảnh DeepFashion được thay bằng sơ đồ có ghi rõ là minh họa; kết quả số giữ nguyên. Khi nhóm trình bày với các ảnh thực đã kiểm tra, dùng bản `FCVG101_slides.pptx` trong thư mục bài làm hoặc gói học nội bộ.

Mạch trình bày sau trang bìa:

- Trang 2–3: ảnh đầu vào, nhãn `item_id`, ground truth và cách chia dữ liệu.
- Trang 4–5: ba phương pháp, training và tham số nào được cập nhật.
- Trang 6–7: các phép so sánh, Recall, chọn learning rate và checkpoint bằng validation.
- Trang 8–10: xử lý ảnh, kết quả và các trường hợp dự đoán sai.
- Trang 11–13: calibration, filtering/đặc trưng và optical flow.
- Trang 14: kết luận cùng giới hạn của thí nghiệm.

Ưu tiên hiểu trang 2–7 trước khi học các con số kết quả. Tên tác giả ở chân trang 4–5 có link tới paper gốc; ghi chú và report có nguồn đầy đủ. Sơ đồ được vẽ cho code của nhóm, không phải ảnh chụp nguyên pipeline từ paper. Các câu tự kiểm tra bên dưới chỉ dùng lúc học, không nằm trong slide trình bày.

## Câu chuyện trong 40 giây

“Nhóm em làm tìm ảnh cùng sản phẩm trong một kho ảnh. Ảnh cùng loại áo chưa chắc là cùng sản phẩm. Nhóm dùng CLIP để biến ảnh thành vector, so bằng cosine rồi xếp hạng. Nhóm kiểm tra cách xử lý ảnh và hai cách thích nghi model. Trong thí nghiệm đã lưu, LoRA đạt Recall@1 cao hơn adapter. Nhóm cũng kiểm tra lỗi và nêu những điều chưa thể kết luận. Phần OpenCV độc lập thực hiện các kỹ thuật cổ điển mà đề yêu cầu.”

## Cách học với hai notebook

1. Đọc mục 1–2 của notebook Việt. Tự chỉ một ảnh, bbox, item_id và giải thích cái nào vào encoder. Đừng đọc phần model trước khi nói được việc này.
2. Đọc mục 3–4. Chạy bảng đếm tham số, phân biệt tổng model với phần adaptation và ArcFace được học. Vẽ lại ảnh thành 512 số, rồi so một query với ba ảnh bằng ví dụ cosine. Tự tính Recall bằng tay.
3. Đọc mục 5–6. Chỉ ra nơi `backward()` cập nhật tham số và nơi validation chọn checkpoint. Giải thích vì sao test không đi qua `optimizer.step()`.
4. Đọc mục 7–9. Tự đọc bảng kết quả, mở một ảnh sai và chạy lại inference. Nói rõ kết quả cũ, metric tính lại và inference mới khác nhau thế nào.
5. Đọc mục 10–12. Với mỗi thuật toán OpenCV chỉ cần nói được input, output, ý nghĩa và một trường hợp sai.
6. Đóng tài liệu. Nói toàn bài trong hai phút, rồi nhờ bạn hỏi năm câu cơ bản ở dưới. Quên thì mở đúng mục, không đọc lại từ đầu.

Mỗi lượt chỉ học một phần khoảng 10–15 phút. Cuối lượt ghi một câu mình hiểu và một câu còn vướng. Hôm sau tự trả lời trước khi mở notebook. Hai bạn nên đổi vai; người phụ trách data vẫn phải giải thích được model, và ngược lại.

Phạm vi giữ A/B/C và một training loop chung. Học nhãn, vector, metric và cập nhật trọng số trước. Bootstrap là phần bổ sung: mặc định `RUN_BOOTSTRAP=False`, phần xem lỗi và inference vẫn chạy. `METHODS_AND_SCOPE_VI.md` giải thích lý do chọn phương pháp và dẫn tới paper gốc.

## Tự kiểm tra hiểu bài

**1. Input và output chính xác là gì?** Ảnh RGB; crop mode dùng thêm box cho sẵn. Output là danh sách ảnh gallery xếp theo cosine, không phải tên loại áo. Notebook mục 1, 2, 9.

**2. Nhãn là gì?** `item_id` chỉ sản phẩm. Category là loại quần áo, không phải đáp án của retrieval. Nhãn dùng khi train và để chấm sau khi xếp hạng; không đưa vào encoder. Mục 1.

**3. Vì sao chia theo sản phẩm?** Muốn đánh giá sản phẩm mới. Chia theo ảnh có thể cho train và test chứa hai ảnh của cùng sản phẩm, làm câu hỏi đổi thành nhận lại sản phẩm đã học. Mục 1.

**4. Tại sao dùng CLIP mà không train từ đầu?** Pretraining cung cấp đặc trưng thị giác khi dữ liệu và tài nguyên bài tập có hạn. Đề cho phép dùng pretrained model. Nhóm khảo sát thích nghi biểu diễn, không nhận đã tự train CLIP. Mục 3.

**5. Có dùng text encoder không?** Không. Bài này chỉ dùng nhánh ảnh. “Frozen CLIP” là image embedding chưa thích nghi cho dữ liệu này, không phải phân loại zero-shot bằng prompt văn bản. Mục 3.

**6. 512 và 768 là gì?** 768 là hidden width của transformer; projection tạo vector ảnh 512 chiều dùng cho retrieval. 224/32 cho 7×7 patch, thêm CLS là 50 token. Mục 3.

**7. Vì sao cosine?** Sau chuẩn hóa L2, dot product đo độ cùng hướng. Vector gần hướng nhau được xếp gần. Cosine cao không phải xác suất đúng và còn tùy representation. Mục 4.

**8. Recall@K tính thế nào?** Tỷ lệ query có ít nhất một ảnh cùng sản phẩm trong K kết quả đầu. Mỗi query tính một lần. Không chia cho gallery và không đếm tổng số ảnh đúng. Mục 4, 7.

**9. ArcFace vốn cho mặt, dùng cho áo được không?** Cơ chế học embedding theo identity có thể dùng cho identity sản phẩm. Đây là lựa chọn áp dụng loss, không phải kết quả của paper gốc trên áo. Cần đánh giá bằng retrieval thật. Mục 5.

**10. Test có sản phẩm chưa train, sao model vẫn trả lời được?** Lúc test bỏ tâm lớp ArcFace. Encoder tạo embedding cho ảnh mới, so với embedding gallery mới. Khả năng tổng quát hóa là thứ thí nghiệm đo, không phải điều được bảo đảm chỉ vì bỏ classifier. Mục 5, 9.

**11. Frozen weights thì LoRA học cái gì?** W gốc không đổi; ma trận A/B học thêm làm W hiệu dụng đổi thành W+(alpha/r)BA. Các tham số nhỏ có gradient, trọng số gốc không có. Mục 3, 5.

**12. Bao nhiêu tham số train?** B giữ lại 131.072; C giữ lại 294.912. Khi train còn 3.598×512 tâm ArcFace, nên tổng tối ưu lần lượt 1.973.248 và 2.137.088. Nêu rõ mình đang đếm phần nào. Mục 7.

**13. Vì sao crop?** Giả thuyết là giảm nền. Validation của adapter chọn crop. Frozen CLIP lại kém hơn khi crop, nên dữ liệu không ủng hộ câu “crop luôn tốt”. Mục 2, 6, 7.

**14. So sánh có công bằng không?** Chung dữ liệu, backbone, objective, số candidate và budget; mỗi phương pháp có range LR riêng. Tuy vậy capacity, kiến trúc, khởi tạo khác nhau và tuning còn hẹp. Ta so hai chiến lược trong recipe, chưa tách mọi yếu tố. Mục 6.

**15. Có chứng minh LoRA hơn vì sửa bên trong attention không?** Chưa. Đây là một giải thích có cơ sở cơ chế, nhưng muốn khẳng định riêng nó cần đối chứng cùng capacity/tuning và thay vị trí có kiểm soát. Mục 13.

**16. SD và bootstrap interval khác gì?** SD ba seed mô tả dao động train. Bootstrap theo sản phẩm mô tả dao động lấy lại mẫu test, với model cố định. Nhiều ảnh cùng sản phẩm liên quan nên lấy lại cả nhóm. Không cái nào đo hết domain shift. Mục 8.

**17. Chạy lại notebook có train lại số trong report không?** Review không train lại benchmark. Nó tính lại Recall từ rankings, minh họa một bước học và chạy inference mới từ checkpoint. Chọn train để làm lần train mới; kết quả lưu riêng. Mở đầu notebook.

**18. Sao Gaussian làm PSNR thấp hơn?** Ví dụ này giảm từ khoảng 22,98 xuống 21,92 dB. Làm mượt giảm nhiễu nhưng cũng làm mất chi tiết; với ảnh và sigma này, sai số mất chi tiết lớn hơn lợi ích. Không chọn lại ảnh chỉ để số đẹp. Mục 11.

**19. Calibration RMS khoảng 0,41 pixel nói điều gì?** Sai số chiếu lại các corner dùng để fit. Không phải độ chính xác trên mọi ảnh. Không đo ô thật nên translation chỉ theo đơn vị ô. Mục 10.

**20. Optical flow có nhãn chuẩn không?** Ví dụ này không. Output là (u,v) theo pixel. Residual sau warp giảm là kiểm tra consistency, không phải endpoint error. Mask chuyển động cũng được suy từ flow nên không phải annotation độc lập. Mục 12.

**21. Nhóm tự làm gì và dùng lại gì?** Dùng backbone pretrained, các phương pháp và thư viện đã dẫn nguồn. Phần bài tập là tổ chức dữ liệu/split, cấu hình preprocessing, áp dụng thích nghi cho retrieval, thiết kế so sánh, đánh giá lỗi và giải thích đầu ra. Tài liệu/code có hỗ trợ AI; hai bạn cần tự kiểm và hiểu trước khi nhận trình bày. Mục 13.

**22. “Sản phẩm chưa thấy” có nghĩa chưa từng xuất hiện trong pretraining không?** Nhóm chỉ kiểm tra sản phẩm không nằm trong tập adaptation train của bài này. Nhóm không kiểm chứng được toàn bộ dữ liệu pretraining của CLIP, nên không khẳng định nó chưa từng gặp ảnh tương tự trên web. Tách hai phạm vi này khi trả lời.

## Khi bị hỏi ngoài phạm vi

Trả lời theo bốn bước: kết luận ngắn; chỉ bảng/code/ảnh hỗ trợ; nói giới hạn; nêu phép thử cần thêm. Ví dụ: “Trong setting này C cao hơn B khoảng 32,46 điểm phần trăm. Bảng ba seed hỗ trợ điều đó. Nhóm chưa tách capacity khỏi vị trí. Muốn tách sẽ làm đối chứng cùng budget tham số và tuning.”

Nếu chưa đo, nói “nhóm chưa đo”. Sau đó giải thích mình sẽ đo như thế nào. Không cần đoán con số để câu trả lời nghe chắc hơn.
