# Hiểu cách làm và vì sao chọn như vậy

**Một câu:** giữ nguyên CLIP, học thêm một adapter nhỏ phía sau, rồi xem cách chuẩn bị ảnh ảnh hưởng thế nào đến việc tìm đúng sản phẩm.

```text
Ảnh  →  chuẩn bị ảnh      →  CLIP        →  adapter         →  512 số  →  so với kho  →  danh sách ảnh
        full / crop / aug     giữ nguyên     131.072 số được học            cosine
```

## Vì sao chọn từng phần

| Phần | Lý do | Thay bằng gì được |
|---|---|---|
| DeepFashion In-shop | Có mã sản phẩm, khung món đồ và cách chia chính thức | Bộ ảnh sản phẩm khác có mã |
| CLIP ViT-B/32 | Đã học trên rất nhiều ảnh, chạy được trên máy 4 GB | Bộ mã hóa ảnh khác, ví dụ DINOv2 |
| Giữ nguyên CLIP | Học nhanh, dễ thấy riêng tác dụng của adapter | Học lại cả model: mạnh hơn, tốn hơn |
| Adapter 512 → 128 → 512 | Cấu trúc của CLIP-Adapter, nhỏ và dễ giải thích | Lớp tuyến tính đơn giản |
| ArcFace | Kéo ảnh cùng sản phẩm lại gần nhau | Triplet loss |
| Recall@K | Đúng câu hỏi "trong K kết quả đầu có món cần tìm không?" | mAP |

## Kết quả

| Cấu hình | Recall@1 trên test (%) |
|---|---:|
| CLIP, full image | 45,52 |
| CLIP, crop | 43,68 |
| CLIP + adapter, full image | 53,75 |
| **CLIP + adapter, crop** | **56,42** |
| CLIP + adapter, augmentation | 55,03 |

**Điều đáng nhớ:** cùng một phép crop mà CLIP gốc giảm 1,8 điểm, còn adapter tăng 2,7 điểm. Nên chọn cách chuẩn bị ảnh cùng lúc với chọn model.

Vì sao tin được phần crop? Cả ba lượt crop đều cao hơn cả ba lượt ảnh nguyên.

Còn nguyên nhân: một khả năng là CLIP đã quen ảnh có bối cảnh, còn adapter được học lại trên ảnh đã cắt. **Nhóm chưa chứng minh được nguyên nhân này.** Muốn kiểm tra thì thử nhiều mức cắt khác nhau.

## Những số cần phân biệt

| Số | Nghĩa |
|---|---|
| 87.849.216 | trọng số nhánh ảnh của CLIP, không học |
| 131.072 | trọng số adapter, được học và giữ lại |
| 1.842.176 | điểm hẹn ArcFace (3.598 sản phẩm × 512), học xong thì bỏ |

## Chưa thể kết luận

- Chưa thử ảnh người dùng tự chụp, chỉ có ảnh catalogue.
- Crop dùng khung có sẵn. Ngoài đời phải có thêm bước tìm món đồ trong ảnh.
- **Augmentation:** ba lượt học ra 52,9; 53,1; 59,1, lệch nhau quá nhiều. Trung bình tăng chỉ nhờ một lượt, nên không nói được là có lợi hay có hại.
- Nhóm từng xem điểm test ở bản trước của bài. Lần này test không tham gia việc học hay chọn, nhưng không phải chưa từng nhìn thấy.
- Bản trước có thử LoRA (chỉnh cả bên trong CLIP), đạt 88,8% Recall@1. Nhóm để ngoài phạm vi để tập trung vào xử lý ảnh và adapter.

## Nguồn

[DeepFashion](https://mmlab.ie.cuhk.edu.hk/projects/DeepFashion/InShopRetrieval.html) · [CLIP](https://arxiv.org/abs/2103.00020) · [CLIP-Adapter](https://arxiv.org/abs/2110.04544) · [ArcFace](https://arxiv.org/abs/1801.07698) · [OpenCV](https://docs.opencv.org/4.x/)
