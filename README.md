# FCVG101: in-shop product retrieval

One Intro Computer Vision project, with independent OpenCV exercises for Task 3.

Source: https://github.com/trungledang/FCVG101-Computer-Vision . Recorded adaptations and rankings: [coursework-v1 release](https://github.com/trungledang/FCVG101-Computer-Vision/releases/tag/coursework-v1).

**Public copy:** the notebooks have no embedded outputs. `FCVG101_report_public.pdf` omits DeepFashion image examples. The complete report, slides and executed outputs are kept in the local coursework folder. Get the dataset from its owner to reproduce those examples.

## Bắt đầu học (tiếng Việt)

Bạn có thể đọc ngay trên GitHub, chưa cần cài Python. Đi theo thứ tự này:

1. Đọc [phương pháp và phạm vi](METHODS_AND_SCOPE_VI.md): bài toán, input/output, nhãn, A/B/C và phần trọng số được học.
2. Mở [notebook giải thích tiếng Việt](FCVG101_hoc_va_bao_ve_VI.ipynb). Học mục 1–2 về dữ liệu; 3–5 về vector, model và training; 6–9 về thí nghiệm, đánh giá và inference; 10–12 về OpenCV. Dừng ở các câu tự kiểm tra trước khi đọc tiếp.
3. Dùng [hướng dẫn thuyết trình](HUONG_DAN_THUYET_TRINH.md) để hai người đổi vai hỏi và trả lời. [Report public](FCVG101_report_public.pdf) là bản tiếng Anh để đối chiếu cách viết kết quả.

Notebook public hiển thị code và giải thích, không có output ảnh. Các bảng kết quả và số tham số nằm trong phần hướng dẫn và các JSON đi kèm. Để chạy, làm theo **Set up → Resources → Run from beginning to end** bên dưới; bạn cần lấy dataset từ chủ sở hữu. Bắt đầu bằng chế độ `review`; `train` chạy lại các thí nghiệm và tốn nhiều thời gian hơn.

## Files to use

| File | Purpose | Available in |
|---|---|---|
| [FCVG101_end_to_end.ipynb](FCVG101_end_to_end.ipynb) | English notebook: data, preprocessing, models, training, evaluation, inference and Task 3 | GitHub |
| [FCVG101_hoc_va_bao_ve_VI.ipynb](FCVG101_hoc_va_bao_ve_VI.ipynb) | Same code, with detailed Vietnamese explanations and self-check questions | GitHub |
| [FCVG101_report_public.pdf](FCVG101_report_public.pdf) | English report without DeepFashion image examples | GitHub |
| `FCVG101_report.pdf` | Complete English coursework report | Local coursework folder |
| `FCVG101_slides.pptx` | Editable English slides, with Vietnamese speaker notes | Local coursework folder |
| [HUONG_DAN_THUYET_TRINH.md](HUONG_DAN_THUYET_TRINH.md) | A short rehearsal plan and answers to likely questions | GitHub |
| [METHODS_AND_SCOPE_VI.md](METHODS_AND_SCOPE_VI.md) | Beginner explanation, method sources, parameter counts and the agreed coursework scope | GitHub |
| [REVIEW_VI.md](REVIEW_VI.md) | What was corrected, what was removed, and remaining limitations | GitHub |

The report and slides use the recorded v1 experiments. They do not present the rewritten implementation as a new full training run. Review mode recomputes metrics from stored rankings, performs a real gradient update demonstration, reloads a checkpoint and reruns inference. The two notebooks contain identical code cells.

## Set up

Python 3.12 is the tested version. Create a virtual environment, select it as the notebook kernel and install the requirements:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip install jupyterlab
.\.venv\Scripts\python.exe -m ipykernel install --user --name fcvg101
```

For CUDA, install the PyTorch build appropriate to the machine using the official selector at https://pytorch.org/get-started/locally/ . CPU inference also works but is slower. The recorded experiment used an RTX 3050 Ti Laptop GPU with 4 GB VRAM. `environment.json` records the environment used to verify this package.

Acquire DeepFashion In-shop from its owner: https://mmlab.ie.cuhk.edu.hk/projects/DeepFashion/InShopRetrieval.html . Arrange it as follows:

```text
DeepFashion/
  img/...
  list_bbox_inshop.txt
  Eval/list_eval_partition.txt
```

In the first notebook cell, set `DATA` directly, or set `FCVG_DATA` before starting Jupyter:

```powershell
$env:FCVG_DATA = 'E:\path\to\DeepFashion'
```

The local coursework directory is detected automatically. It does not need another copy of the dataset.

## Resources

Run `python tools/download_public_resources.py` from this folder to obtain the pinned CLIP checkpoint, OpenCV samples and recorded adaptations/rankings. This downloads approximately 630 MB and skips files already present. The notebook can also fetch CLIP through Hugging Face automatically if it is not available locally.

The trained adaptations and recorded rankings are in `FCVG101_model_resources.zip`. Extract it **into this folder** so that it creates `results_v1/`. JSON summaries are small enough to include in the source ZIP. The full manifest checks that the model and ranking files match the recorded artifacts.

Public resources:

- CLIP: `openai/clip-vit-base-patch32`, revision `3d74acf9a28c67741b2f4f2ea7635f0aaf6f0268`.
- OpenCV: chessboard `left*.jpg` images and `vtest.avi`, from the official sample repository.
- Trained models: [download the recorded resource ZIP](https://github.com/trungledang/FCVG101-Computer-Vision/releases/download/coursework-v1/FCVG101_model_resources.zip). The same URL is saved in `resource_links.json` and the report.

## Run from beginning to end

Start Jupyter in this folder, open the English notebook, choose the installed Python kernel, and select **Restart Kernel and Run All**. The default is `MODE = "review"`. It runs data inspection, preprocessing examples, model definitions, one illustrative gradient step, metric verification, inference and all OpenCV exercises. On the tested GPU the full review takes about two minutes. Timing depends on hardware and cached resources.

Section 3 counts parameters directly from the instantiated models: the retrieval model, its trainable adaptation, the training-only ArcFace prototypes and the total optimised during training. `CONFIG` supplies the adapter/LoRA settings and training defaults. `RUN_BOOTSTRAP = False` skips only the optional confidence-interval calculation; validation-based selection, failure examples and inference still run.

To run training instead, change the first cell to `MODE = "train"` or set `FCVG_MODE=train` before starting the kernel. Training runs the small learning-rate searches, the three preprocessing settings, and the three-seed adaptation comparison. It selects checkpoints using validation before the final test stage and saves results in `new_runs/`. This takes hours rather than presentation time. Use an empty `new_runs/` directory for an independent repeat. The supplied report continues to describe v1 until it is explicitly updated from those new results.

The rewritten training loop advances its cosine schedule only after a successful mixed-precision optimiser update. The historical v1 code advanced it even if gradient scaling skipped an update. The new path is therefore a documented reproduction of the experimental recipe with that correction, not a promise of bitwise identical results.

The rewritten training code has also completed two full-data, eight-epoch seed-0 checks with crop inputs. Test R@1 is **57.08% for the adapter and 88.81% for LoRA**, compared with 57.12% and 88.75% for historical seed 0. These checks use the previously selected rates; they do not replace the historical three-seed table. See `reproduction_seed0/README.md` for the protocol, histories and separate resource download.

## Read the results correctly

The input is an RGB image and, for crop mode, a supplied box. The output is an image ranking. Labels are product identities, not clothing categories. Test products are excluded from training. ArcFace uses 3,598 training identities; its training-only prototypes are discarded for retrieval.

The recorded crop-input test Recall@1 is 43.68% for frozen CLIP, 56.39% for the adapter and 88.84% for LoRA. B/C values are means over three seeds. The result describes this experiment. It does not isolate adaptation location from capacity, architecture or tuning, and does not establish performance on consumer photographs.

## Submission and version control

[Download the current source ZIP](https://github.com/trungledang/FCVG101-Computer-Vision/releases/latest/download/FCVG101_source.zip).

`FCVG101_source.zip` contains the notebooks, requirements, summaries, manifest and instructions. It excludes the dataset, weights, rankings, executed image outputs and local environment. The PDF report and source ZIP are each checked against the brief's 5 MB limit. Keep the separately hosted model resources accessible to the marker.

`verification/` contains local execution evidence, render previews and the small training checks. `_build/` contains local artifact-generation tools. Neither is required to understand or run the main notebook.

For local reading with outputs already visible, open `verification/FCVG101_hoc_va_bao_ve_VI.executed.ipynb`. Its code is identical to the English notebook; the verified English-run outputs are copied into the Vietnamese explanations. `verification_summary.json` records the executed source fingerprint and the checks that passed.

The supplied `.gitignore` keeps data, weights, caches and local generated artifacts out of Git. The public repository includes source, small result summaries, learning notes and the public report. Replace group details as needed and follow the module's AI-assistance policy.
