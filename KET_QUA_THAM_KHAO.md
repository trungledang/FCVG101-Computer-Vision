# Kết quả tham khảo: DeepFashion In-shop

Ngày kiểm tra: 14–15/12/2026. Các điểm dưới đây do tác giả từng bài công bố, nhóm **không tự chạy lại**.

**Dùng để làm gì?** Để biết bài mình đang ở đâu. Không dùng để nói nhóm hơn hay kém một kỹ thuật nào, vì mỗi bài dùng model, dữ liệu học trước và cách train khác nhau.

## 1. Cùng đề bài nghĩa là gì?

Cùng dữ liệu, cùng cách chia test và cùng cách chấm. Số đếm từ `list_eval_partition.txt` mà code đang dùng:

| Mục | Giá trị |
|---|---|
| Tổng | 52.712 ảnh, 7.982 sản phẩm |
| Train chính thức | 25.882 ảnh, 3.997 sản phẩm |
| Test query | 14.218 ảnh, 3.985 sản phẩm |
| Test gallery | 12.612 ảnh, 3.985 sản phẩm |

[Trang dữ liệu](https://mmlab.ie.cuhk.edu.hk/projects/DeepFashion/InShopRetrieval.html) chỉ mô tả và cho tải dữ liệu, không đăng kết quả model nào.

## 2. Kết quả của nhóm

| Model | R@1 | R@10 | R@20 |
|---|---:|---:|---:|
| CLIP gốc, ảnh nguyên | 45,52 | 74,34 | 80,67 |
| CLIP gốc, ảnh crop | 43,68 | 73,27 | 79,80 |
| **CLIP + adapter, cấu hình được chọn** (trung bình 3 seed) | 56,42 | 85,08 | 89,85 |

Nguồn: `results/*.json`. Nhóm giữ lại 10% sản phẩm train làm validation, nên chỉ train trên 23.370 ảnh. Test giữ nguyên.

## 3. Bài báo cùng đề bài

| Bài báo | Model | R@1 | R@10 | R@20 | Số ảnh có khớp không? |
|---|---|---:|---:|---:|---|
| [Dynamic Sampling](https://arxiv.org/pdf/2004.11624) (2020) | BD*, 512 chiều | 89,8 | 97,6 | 98,3 | Khớp (Bảng 1; điểm ở Bảng 3) |
| [STIR](https://arxiv.org/pdf/2304.13393) (2023) | ViT-Triplet | 92,1 | 98,5 | 99,1 | Khớp, trừ một số nghi in nhầm (ghi chú 1) |
| [Region-Aware CLS](https://arxiv.org/pdf/2610.10991v1) (2026) | DINOv2-reg | 92,9 | 98,4 | 98,9 | Nhiều khả năng khớp (ghi chú 2) |
| [Unicom](https://arxiv.org/pdf/2304.05884) (ICLR 2023) | ViT-B/32, có fine-tune | 94,8 | – | – | Khớp (phụ lục, trang 16; điểm ở Bảng 4) |
| [Unicom](https://arxiv.org/pdf/2304.05884) (ICLR 2023) | ViT-L/14-336, có fine-tune | 96,7 | – | – | Khớp |

1. STIR ghi query là 14.**128**, nhưng cũng ghi tổng test 26.830 và gallery 12.612, suy ra query phải là 14.218.
2. Bài ghi đúng 52.712 ảnh và cách chia mặc định, nhưng ghi 7.**896** sản phẩm thay vì 7.982, và không ghi riêng query/gallery.

## 4. FashionNet 2016: chỉ là mốc lịch sử

[FashionNet](https://www.cv-foundation.org/openaccess/content_cvpr_2016/papers/Liu_DeepFashion_Powering_Robust_CVPR_2016_paper.pdf) là model trong chính bài báo giới thiệu DeepFashion. Cùng ý tưởng bài toán, nhưng **khác phiên bản dữ liệu**:

| | Bài báo 2016 | Dữ liệu công bố, nhóm đang dùng |
|---|---:|---:|
| Số ảnh | 54.642 | 52.712 |
| Số sản phẩm | 11.735 | 7.982 |

FashionNet: top-1 **53,2** (do [bài này](https://arxiv.org/pdf/1908.09943) và [bài này](https://arxiv.org/pdf/1710.11446) trích lại), top-20 **76,4** (ghi trong bài gốc).

**Không nói "nhóm em hơn bài 2016".** Hai bên không làm cùng một đề.

## 5. Câu có thể dùng khi thuyết trình

> Trên cách chia chính thức của DeepFashion In-shop, CLIP gốc đạt 45,5% Recall@1 và adapter của nhóm đạt 56,4%. Các hệ thống mạnh gần đây đạt khoảng 90–95% trở lên vì học lại cả model. Mục tiêu của nhóm là hiểu cách chuẩn bị ảnh và một adapter nhỏ tác động thế nào, không phải đạt điểm cao nhất.
