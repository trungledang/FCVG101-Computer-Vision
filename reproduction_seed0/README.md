# Fresh execution of the rewritten training code

These two seed-0 checks use the complete training split, pretrained CLIP, crop inputs and eight epochs. The rates were fixed in advance from the recorded validation choices: adapter 0.003, LoRA 0.0003. Each checkpoint is selected by validation Recall@1. The test gallery contains all 12,612 images.

| Strategy | Validation R@1 | Test R@1 | Test R@10 | Test R@20 |
|---|---:|---:|---:|---:|
| adapter | 79.56 | 57.08 | 85.63 | 90.27 |
| lora | 92.68 | 88.81 | 97.50 | 98.40 |

The historical seed-0 test R@1 values are 57.12% and 88.75%, respectively. The fresh numbers are close, but the code is not bitwise identical: it skips schedule advancement after overflowed fp16 steps and uses an explicit data-loader seed. These checks establish real full-data execution for the selected settings. They do not replace the historical three-seed experiment or rerun its full learning-rate/preprocessing search.

To repeat one check, execute the English notebook through the training-function definition, then call `train_model("adapter", "crop", 0, 0.003, epochs=8)` or `train_model("lora", "crop", 0, 0.0003, epochs=8)`. Evaluate the selected model with `evaluate(model, test_q, test_g, "crop")`. The regular `MODE="train"` path runs the full planned search/comparison instead.

[Download these fresh adaptations and rankings](https://github.com/trungledang/FCVG101-Computer-Vision/releases/download/coursework-v1/FCVG101_reproduction_seed0.zip). Extract into the project folder. The regular review mode uses the separate v1 resource bundle.

JSON files preserve validation history, final metrics and wall time. Fresh wall time includes training, validation and final test evaluation; it is not an inference-latency benchmark. Fingerprints were generated after completion. No dataset images or raw annotations are included.
