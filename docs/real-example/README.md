# Real-image upload example (DENTEX) — separate license

`dentex-upload-demo.png` is a screenshot of the v0.4 workbench after locally uploading:

- **DENTEX validation image `val_15.png`** (real panoramic dental X-ray), and
- a **ground-truth annotation overlay** drawn from DENTEX annotations (Impacted / Caries), **not an AI prediction**.

It is included here only to show how a real, publicly licensed research image can be loaded into the local upload demo. It is **not** jaw osteomyelitis, **not** CT/CBCT, **not** ICG fluorescence, and **not** model output.

`demo-v04.gif` is a 7-step demo loop captured from the same local upload session (upload modal → overlay → back to original → feedback + needs-review → review packet → inbox → dashboard). Same CC BY-NC-SA 4.0 terms apply; the GT annotation overlay watermark is visible in the frames.

## Source and citation

- Dataset: **DENTEX — Dental Enumeration and Diagnosis on Panoramic X-rays Challenge** (MICCAI 2023).
- Data: https://huggingface.co/datasets/ibrahimhamamci/DENTEX (validation set, `val_15.png`)
- Code/challenge: https://github.com/ibrahimethemhamamci/DENTEX · https://dentex.grand-challenge.org/
- Citation: Hamamci et al., “DENTEX: An Abnormal Tooth Detection with Dental Enumeration and Diagnosis Benchmark for Panoramic X-rays”, arXiv:2305.19112 / MICCAI 2023.

## License (applies to this screenshot and the underlying DENTEX image)

**CC BY-NC-SA 4.0** — Attribution-NonCommercial-ShareAlike 4.0 International: https://creativecommons.org/licenses/by-nc-sa/4.0/

- Non-commercial use only; give appropriate credit; derivative works under the same license.
- This screenshot is **not** covered by the repository's MIT license. The code and original text remain MIT; DENTEX-derived image/screenshot is CC BY-NC-SA 4.0.
- If you republish or adapt it, keep attribution and the watermark (“GROUND-TRUTH annotations, NOT an AI prediction; CC BY-NC-SA 4.0”) and do not imply clinical validation or AI model output.

## What the screenshot shows

- v0.4 **local upload mode**: source labels read 本机上传图像 / 未上传服务器 / 未运行推理.
- Right card is **图像与图层** (not AI metrics): 用户上传图层; 白光原图 已加载; 叠加层 已上传; 预测层 未提供.
- The banner `DENTEX validation (val_15) - GROUND-TRUTH annotations, NOT an AI prediction - CC BY-NC-SA 4.0` is visible at the bottom of the image.
- The workbench does **not** run real inference; no Dice/confidence numbers appear in upload mode; no patients are identifiable in DENTEX public research data.

For a complete local trial, see `v62-示例真实影像_DENTEX` in the delivery folder (not committed to this repo); that folder includes the original image and overlay.
