# Attribution and data access

This is an educational Computer Vision project. It uses existing methods and libraries rather than claiming a new retrieval algorithm.

| Component | Source |
|---|---|
| DeepFashion In-shop | https://mmlab.ie.cuhk.edu.hk/projects/DeepFashion/InShopRetrieval.html |
| Pretrained CLIP | https://github.com/openai/CLIP and the pinned Hugging Face checkpoint in README |
| Output-adapter architecture | https://github.com/gaopengcuhk/CLIP-Adapter |
| LoRA implementation | https://github.com/huggingface/peft |
| ArcFace implementation | https://kevinmusgrave.github.io/pytorch-metric-learning/losses/ |
| Classical CV and sample inputs | https://github.com/opencv/opencv and https://docs.opencv.org/4.x/ |

Each third-party component retains its own licence. No licence for those components is replaced by this repository.

DeepFashion's agreement restricts redistribution and permits non-commercial research use. The public repository does not redistribute its images or raw annotations. Obtain the data directly from the owner. The notebooks are committed without outputs. The public report omits dataset image examples; the complete local coursework report contains the examples used for explanation. Do not upload the local executed notebooks or dataset images as a dataset mirror.

The release contains trained adaptation matrices, experimental summaries and predicted gallery indices. It does not contain DeepFashion pixels, raw annotation tables or the pretrained CLIP checkpoint. These resources accompany an educational/non-commercial experiment; consult the underlying data and model terms for reuse.

AI assistance was used to prepare and check code and learning materials. The group should review the work, understand its claims and follow the module's disclosure policy. A student's understanding is not established merely by the presence of an executed notebook.
