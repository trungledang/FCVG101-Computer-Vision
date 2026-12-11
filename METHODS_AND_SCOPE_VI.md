# Hiểu phương pháp và căn cứ lựa chọn

Rà soát ngày 11/12/2026. Dành cho hai thành viên bắt đầu học CV/ML.
Phạm vi đã chốt: giữ A/B/C, làm rõ code và cách học. Notebook đã có đếm tham số trực tiếp, cấu hình được nối vào model/training và bootstrap tùy chọn. Report, slide và số liệu thí nghiệm giữ nội dung đã kiểm chứng.

## 1. Câu hỏi vừa sức cho môn Intro

“Với cùng một bộ trích đặc trưng ảnh pretrained và cùng cách đánh giá, xử lý ảnh và thích nghi một phần nhỏ mô hình ảnh hưởng thế nào đến việc tìm đúng sản phẩm?”

Input là ảnh RGB; cấu hình crop cần thêm bounding box có sẵn. Nhãn là mã sản phẩm (`item_id`), không phải loại áo. Output là danh sách ảnh gallery xếp hạng. Nhóm đánh giá catalog-to-catalog, chưa chứng minh tìm ảnh khách hàng chụp ngoài đời.

Chọn DeepFashion In-shop vì bài toán và nhãn phù hợp, có nhiều góc chụp cùng sản phẩm, annotation và phân chia chính thức, cùng tài liệu nghiên cứu để đối chiếu. Trang chủ hiện ghi 52.712 ảnh, 7.982 sản phẩm. Không dùng con số của benchmark DeepFashion khác hoặc một subset cá nhân để so trực tiếp. [Nguồn dataset](https://mmlab.ie.cuhk.edu.hk/projects/DeepFashion/InShopRetrieval.html).

## 2. CLIP đã học gì; vì sao còn cần thích nghi?

CLIP được pretrain để ghép ảnh với văn bản trên 400 triệu cặp ảnh–text. Bài mình chỉ lấy image encoder, không sử dụng text encoder hay caption làm input. Kiến thức thị giác có sẵn giúp bắt đầu từ một biểu diễn hữu ích. [Paper CLIP](https://arxiv.org/abs/2103.00020).

Một mô hình nhận ra “áo trắng” tốt chưa chắc phân biệt được hai mã áo trắng gần giống nhau. Vì vậy, chọn CLIP là chọn một điểm xuất phát có tài liệu và checkpoint rõ, không phải khẳng định nó đã tối ưu cho exact-product retrieval.

ViT-B/32 là một biến thể cụ thể: ảnh 224×224, patch 32×32, 12 transformer blocks, hidden width 768, output ảnh 512 chiều. “32” là kích thước patch, không phải số triệu tham số. CLIP B/32 không được chứng minh là backbone tốt nhất cho bài này; nhóm chưa thực hiện một cuộc tuyển chọn mọi backbone.

Tham số là các số mà mô hình có thể học. Đóng băng nghĩa là giữ nguyên các trọng số pretrained khi cập nhật, không phải bỏ chúng ra khỏi hệ thống.

## 3. Đã đếm lại bao nhiêu tham số?

Mục 3 trong notebook đếm trực tiếp các model được dựng trên CPU; thao tác đếm không huấn luyện. Một phép kiểm tra bổ sung dùng cấu trúc trên thiết bị `meta` để đếm cả CLIP đầy đủ mà không nạp weights hoặc cấp phát GPU. Kết quả được lưu trong [verification_summary.json](verification_summary.json). Đây là kiểm tra cấu trúc, không phải một lần train benchmark mới.

| Phần | Số tham số |
|---|---:|
| CLIP đầy đủ, gồm image/text và các phần liên quan | 151.277.313 |
| Nhánh ảnh có projection mà notebook dùng | 87.849.216 |
| Adapter giữ lại để retrieval | 131.072 |
| LoRA giữ lại để retrieval | 294.912 |
| ArcFace chỉ dùng khi huấn luyện B hoặc C | 1.842.176 |

| Cấu hình | Trọng số CLIP gốc được cập nhật | Tham số thích nghi được học | Tổng tối ưu khi train, gồm ArcFace |
|---|---:|---:|---:|
| A: frozen | 0 | 0 | 0 |
| B: output adapter | 0 | 131.072 | 1.973.248 |
| C: LoRA | 0 | 294.912 | 2.137.088 |

131.072 và 294.912 lần lượt bằng khoảng 0,15% và 0,34% số tham số nhánh ảnh gốc. Đây chỉ là tỷ lệ phần thích nghi, chưa tính ArcFace. Mô hình C lúc inference vẫn gồm khoảng 88,14 triệu tham số trong cấu trúc chưa merge; không thể nói cả mô hình chỉ có 295 nghìn tham số.

Để tự kiểm, chạy tới mục 3 của notebook. Bản local còn có `verification/parameter_audit.py` cho phép đếm bằng cấu trúc `meta`; nó cần config checkpoint và annotation theo README và không thuộc phần source tối thiểu để nộp.

## 4. Adapter và LoRA là hai phương án riêng

**A — Frozen:** giữ nguyên nhánh ảnh CLIP để có mốc chưa thích nghi cho dữ liệu này. Cấu hình A không có bước cập nhật trọng số.

**B — Output adapter:** lấy vector ảnh `f` gồm 512 số, đưa qua hai lớp 512→128→512 rồi trộn với vector cũ: `z = 0.8*f + 0.2*g(f)`. Chỉ học mạng nhỏ `g` và phần ArcFace khi train. 0,2 là hệ số trộn đặc trưng, không phải tỷ lệ trọng số được học. Hai lớp không có bias nên có `512*128 + 128*512 = 131.072` tham số.

Thiết kế này dựa trên ý tưởng bottleneck + residual blending của [CLIP-Adapter](https://arxiv.org/abs/2110.04544). Paper gốc nghiên cứu few-shot classification; bài mình áp dụng nhánh adapter ảnh cho product retrieval với objective khác, không phải tái lập nguyên vẹn thí nghiệm gốc.

**C — LoRA:** thay vì sửa trực tiếp ma trận pretrained `W0`, học hai ma trận mỏng `U,V` để phép tính dùng `W_effective = W0 + (alpha/r)*U*V`. `W0` không đổi nhưng đầu ra encoder có thể đổi nhờ phần cộng thêm. [Paper LoRA](https://arxiv.org/abs/2106.09685).

Notebook đặt `r=8`, `alpha=16`, dropout=0,1 vào `q_proj` và `v_proj` của cả 12 blocks. Mỗi projection 768→768 có thêm `768*8 + 8*768` số; 24 projection tạo `24*(768*8 + 8*768) = 294.912` tham số. Không có adapter B trong cấu hình C.

LoRA vẫn cần truyền gradient qua các phép tính bên trong encoder để cập nhật các ma trận mới. Vì thế “đóng băng trọng số gốc” không đồng nghĩa “toàn encoder chạy trong no_grad” khi train LoRA. Số tham số học giảm mạnh không có nghĩa thời gian hoặc VRAM giảm theo cùng tỷ lệ.

## 5. Training hiện tại hoạt động ra sao?

```text
Ảnh train + mã sản phẩm
    ↓
[1 · Xử lý ảnh] → tensor RGB 224×224, theo full/crop/augmentation
    ↓
[2 · Chọn B hoặc C] → một vector ảnh 512 số
    B: CLIP frozen → output adapter; C: CLIP với LoRA q/v
    ↓
[3 · ArcFace + item_id] → loss, thể hiện độ sai với identity train
    ↓
[4 · Backward + AdamW] → cập nhật adapter/LoRA và các tâm lớp
    trọng số pretrained gốc vẫn giữ nguyên
    ↓
[5 · Validation retrieval] → chọn checkpoint có Recall@1 tốt nhất
    ↓
[6 · Inference/test] → bỏ ArcFace, giữ encoder đã chọn
    query/gallery → vector chuẩn hóa → cosine → danh sách ảnh
```

ArcFace học một hướng đại diện cho mỗi identity train, khuyến khích đặc trưng nhận đúng identity với khoảng cách góc phân biệt hơn. Bài mình có 3.598 identity train, nên phần tâm lớp có `3.598*512 = 1.842.176` tham số. [Paper ArcFace](https://arxiv.org/abs/1801.07698) giới thiệu phương pháp cho nhận diện mặt; việc dùng nó cho retrieval ngoài khuôn mặt cũng có tiền lệ ở [Unicom, mục 4.1](https://arxiv.org/html/2304.05884).

Khi retrieval, nhóm không dự đoán một trong 3.598 lớp train. Nhóm bỏ các tâm lớp, so đặc trưng ảnh mới với gallery. Test chứa các sản phẩm khác tập adaptation train; khả năng tìm được chúng là điều thí nghiệm kiểm tra, không phải điều được bảo đảm.

Cấu hình hiện tại: AdamW, batch 64, 8 epochs, weight decay 0,0001, cosine schedule, mixed precision khi có CUDA; learning rate cho ArcFace 0,01. Grid nhỏ cho adapter/LoRA được chấm trên validation. Rate đã chọn lần lượt 0,003 và 0,0003; cả hai ở biên trên của grid, nên không gọi đó là cấu hình tối ưu toàn cục. Test không dùng để cập nhật trọng số; kết quả test đã được xem khi phát triển nên không gọi là kiểm chứng hoàn toàn chưa được quan sát.

Train thực tế dùng 23.370 ảnh thuộc 3.598 sản phẩm, sau khi tách 399 identity validation từ official train. Test có 14.218 query và 12.612 gallery. Cần ghi việc giữ validation này khi đối chiếu paper dùng toàn bộ official train.

## 6. Kết quả của mình và các mốc từ nghiên cứu

So sánh trực tiếp trong bài: cùng crop input, A R@1=43,68%; B=56,39%; C=88,84%. B/C là trung bình ba seed. Đây là so sánh các chiến lược trong recipe hiện tại, chưa tách riêng ảnh hưởng của kiến trúc, vị trí, capacity và tuning.

Khảo sát full/crop/augmentation hiện giữ B cố định, seed 0. Nó phục vụ câu hỏi xử lý ảnh và không chứng minh một preprocessing luôn tốt cho mọi encoder.

Các số dưới đây là **kết quả tác giả báo cáo**, không phải do nhóm tái lập trên cùng protocol:

| Tham chiếu | In-shop R@1 | Cần hiểu thêm |
|---|---:|---|
| Unicom ViT-B/32, supervised retrieval | 94,8% | Khác pretraining và recipe fine-tune |
| Unicom ViT-L/14-336, supervised retrieval | 96,7% | Khác backbone và độ phân giải |
| STIR-Symmetric, rerank top 5 | 95,0% | Có bước xử lý thêm từng cặp query/candidate |
| Region-Aware CLS Token Augmentation, 10/2026 | 92,9% | DINOv2-reg, multi-vector, train toàn vision encoder |

Nguồn: [Unicom bảng 4](https://arxiv.org/html/2304.05884), [STIR bảng 1](https://arxiv.org/html/2304.13393), [Region-Aware bảng I/mục IV-B](https://arxiv.org/html/2610.10991v1). Đây là các mốc đã kiểm tra, không phải chứng nhận rằng số lớn nhất trong bảng là SOTA ngày nay hoặc trần của dataset.

Unicom dùng 128 V100 ở giai đoạn pretraining LAION400M; nguồn không nói fine-tune In-shop bắt buộc cần từng ấy GPU. Nhóm mình cũng thừa hưởng CLIP pretraining lớn. Chi phí pretraining cao không loại trừ việc dùng checkpoint công khai để inference trên máy nhỏ.

STIR dùng ViT-S/16, nhỏ hơn nhánh ảnh CLIP-B/32, nhưng có recipe học và reranking riêng; paper ghi train bằng hai V100. Đây là ví dụ chống lại suy luận “paper cao hơn chỉ vì nhiều tham số hơn”. Cách học, dữ liệu, resolution và xử lý sau cùng đều có thể khác.

Paper gần đây 10/2026 dùng full-encoder training và batch 1.024 cho In-shop, nhưng đoạn implementation đã đọc không cho biết GPU cụ thể. Metadata của bài ghi 7.896 identity, khác 7.982 trên trang dataset chính thức; chưa đối chiếu đầy đủ sai khác này. Không dùng kết quả ấy như đối chứng đã được nhóm tái lập cùng protocol hoặc tự điền cấu hình máy khi nguồn không nói.

## 7. Điều có thể khẳng định về tài nguyên

GPU kiểm tra bằng nvidia-smi: RTX 3050 Ti Laptop, 4 GB VRAM. Các lần chạy mới đủ dữ liệu/tám epochs đã hoàn thành: adapter R@1=57,08%, LoRA=88,81% ở seed 0. [Bằng chứng và protocol](reproduction_seed0/README.md).

Wall time LoRA mới khoảng 19,5 phút, bao gồm train, validation và test; đây không phải latency inference hoặc thời gian chỉ riêng backward. Không suy ra speedup so full fine-tuning vì nhóm chưa đo full fine-tuning cùng điều kiện; cũng chưa có đối chứng peak VRAM đầy đủ. Ít tham số tối ưu là một sự thật cấu trúc; hiệu quả tài nguyên tổng thể cần số đo riêng.

Mục tiêu vừa sức: chứng minh thích nghi ít trọng số có cải thiện so frozen trên máy nhóm và giải thích các giới hạn. Chưa có căn cứ nhận “gần SOTA”, “tốt nhất cho GPU 4 GB” hoặc “hiệu quả hơn các paper mạnh”.

## 8. Phạm vi đã chốt và điều kiện đổi

Phạm vi giữ trong notebook: A/B/C hiện có, cùng một câu chuyện và một training loop. B có vai trò cụ thể ở khảo sát full/crop/augmentation; C cho thấy một cách thích nghi khác với kết quả tốt hơn trong recipe. Bootstrap tắt theo mặc định. Hai bạn cần học nhãn, vector, metric, loss và phần được cập nhật trước; bài không nhận đã chứng minh nguyên nhân riêng của chênh lệch hoặc tối ưu toàn cục so với paper.

Rủi ro lớn nhất là nhóm học tên phương pháp nhưng chưa hiểu nhãn, loss và phần được cập nhật. Kiểm tra bằng cách mỗi người tự giải thích: (1) một query được chấm đúng ra sao; (2) tham số nào thay đổi ở A/B/C; (3) vì sao bỏ ArcFace vẫn tìm được sản phẩm mới. Cần giải thích cả ba bằng ví dụ, không chỉ đọc định nghĩa.

Nếu sau khi học có hướng dẫn nhóm vẫn chưa nói được, rút về frozen + một cách thích nghi. Xóa B không nhất thiết phải train mới: frozen-full → frozen-crop → LoRA-crop có thể tạo baseline và hai thay đổi có kiểm soát về preprocessing/representation, nhưng phải viết lại Task 1/report, bỏ câu chuyện augmentation và minh bạch rằng crop của C trước đây được chọn nhờ khảo sát B. Nếu muốn giữ nguyên khảo sát full/crop/augmentation mà bỏ B, cần thí nghiệm thay thế. Đề cũng cho phép frozen-only; đó là phương án đơn giản hơn nếu trọng tâm chuyển sang khảo sát xử lý ảnh.

## 9. Một câu giải thích có thể dùng khi bảo vệ

“Nhóm em khảo sát truy hồi đúng sản phẩm từ ảnh catalog. Nhóm dùng nhánh ảnh CLIP pretrained làm điểm xuất phát, so cấu hình chưa thích nghi với hai cách thích nghi ít trọng số. Nhóm chọn phương pháp dựa trên các nguồn CLIP, CLIP-Adapter, LoRA và ArcFace; áp dụng chúng vào dữ liệu In-shop, so sánh xử lý ảnh, đánh giá trên sản phẩm khác tập train và phân tích lỗi. Nhóm chưa tái lập hoặc tuyên bố vượt các kết quả mạnh trong tài liệu.”

Chỉ dùng câu này sau khi tự đọc và kiểm tra được các nguồn và bước thực hiện liên quan. AI có thể giúp tìm tài liệu; căn cứ khoa học là paper, code, protocol và kết quả đã kiểm chứng. Không kể một quá trình tìm kiếm hoặc thực nghiệm mà nhóm chưa thực hiện.
