# Finding the same garment with CLIP

FCVG101 Introduction to Computer Vision. Trung and Phong.

Given one photograph of a garment, find other photographs of the **same product** in a catalogue of 12,612 images. We keep a pretrained CLIP image encoder fixed, train a small adapter on its output, and test how the preparation of the photograph changes the result.

| Test result on 14,218 queries (%) | Recall@1 | Recall@10 | Recall@20 |
|---|---:|---:|---:|
| CLIP, full image | 45.52 | 74.34 | 80.67 |
| CLIP, crop | 43.68 | 73.27 | 79.80 |
| CLIP + adapter, full image | 53.75 | 82.07 | 87.37 |
| **CLIP + adapter, crop** | **56.42** | **85.08** | **89.85** |
| CLIP + adapter, augmentation | 55.03 | 83.20 | 88.16 |

Adapter rows are means over three training runs. Cropping to the garment lowers CLIP alone by 1.8 points and raises the trained adapter by 2.7 points, so image preparation and model need to be chosen together. The three augmentation runs disagree strongly (52.9, 53.1, 59.1 Recall@1), so we draw no conclusion about augmentation.

**Bắt đầu học bằng tiếng Việt:** đọc [notebook tiếng Việt](FCVG101_hoc_va_bao_ve_VI.ipynb) (có sẵn kết quả, không cần chạy), xem [slide](FCVG101_slides_public.pdf), rồi tập nói theo [hướng dẫn thuyết trình](HUONG_DAN_THUYET_TRINH.md).

## Files

| File | What it is |
|---|---|
| [FCVG101_end_to_end.ipynb](FCVG101_end_to_end.ipynb) | Main notebook: data, model, training, evaluation, inference, Task 3 |
| [FCVG101_hoc_va_bao_ve_VI.ipynb](FCVG101_hoc_va_bao_ve_VI.ipynb) | The same code with Vietnamese explanations and self-check questions |
| [FCVG101_report_public.pdf](FCVG101_report_public.pdf) | Report |
| [FCVG101_slides_public.pptx](FCVG101_slides_public.pptx), [PDF](FCVG101_slides_public.pdf) | 16 slides in English with Vietnamese speaker notes |
| [HUONG_DAN_THUYET_TRINH.md](HUONG_DAN_THUYET_TRINH.md) | Rehearsal plan and likely questions (Vietnamese) |
| [METHODS_AND_SCOPE_VI.md](METHODS_AND_SCOPE_VI.md) | Why we chose this method, and its limits (Vietnamese) |
| [KET_QUA_THAM_KHAO.md](KET_QUA_THAM_KHAO.md) | Published results on the same dataset, with sources (Vietnamese) |
| `results/` | Scores, training history and settings of every run |

The dataset terms do not allow public redistribution of its photographs. Public files therefore show drawings instead; all numbers are identical to the coursework version.

## Run

Tested with Python 3.12 on Windows, RTX 3050 Ti Laptop GPU (4 GB). CPU works but is slower.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt jupyterlab
.\.venv\Scripts\python.exe tools\download_public_resources.py
.\.venv\Scripts\python.exe -m jupyter lab FCVG101_end_to_end.ipynb
```

For a GPU, first install the matching PyTorch build from https://pytorch.org/get-started/locally/ .

1. Get DeepFashion In-shop from [its owner](https://mmlab.ie.cuhk.edu.hk/projects/DeepFashion/InShopRetrieval.html) and arrange it as below. Set its location in the first notebook cell, or in the environment variable `FCVG_DATA`.

   ```text
   DeepFashion/
     img/...
     list_bbox_inshop.txt
     Eval/list_eval_partition.txt
   ```
2. `download_public_resources.py` fetches the pinned CLIP weights, the OpenCV samples and our [trained adapters and rankings](https://github.com/trungledang/FCVG101-Computer-Vision/releases/download/coursework-v2/FCVG101_model_resources.zip), about 630 MB in total.
3. Choose **Restart Kernel and Run All**.

`MODE = "review"` (default) recomputes every score from the saved rankings, performs one real training step, and searches again with the trained adapter. `MODE = "train"` repeats the full experiment into `new_runs/`; this takes hours and continues from finished runs if interrupted.

## Reading the results

- A result is correct only when it has the query's product identity. Similar-looking garments are not enough.
- Validation chose the learning rate, the epoch and the image preparation. Test results of an earlier project version had been seen before, so the test set is separate from training and selection, not a never-seen examination.
- All photographs are catalogue photographs, and cropping uses boxes supplied with the dataset. Customer photographs were not tested.

Sources and licences: [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). AI assistants were used to prepare and check code, text and figures; the group is responsible for reviewing and explaining the work.
