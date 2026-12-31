# ModelLab

Run larger language models locally on Apple silicon. Pick a model below to get its Mac launcher, download the weights or see the measurements behind it.

| Model and setup | Format | Text weights | Downloads and tests |
| --- | --- | ---: | --- |
| [Muse Glimmer 1.5 30B Mixed](https://github.com/RishTheFish21/muse-mac) | GGUF · llama.cpp | 10.74 GB | [Weights](https://huggingface.co/RishTheFish/Muse-Glimmer-1.5-30B-Mixed-GGUF) · [Results](https://github.com/RishTheFish21/muse-mac/blob/main/RESULTS.md) · [Test your Mac](https://github.com/RishTheFish21/muse-mac/blob/main/CONTRIBUTING.md) |
| [Qwen4-35B-A3B C6](https://github.com/RishTheFish21/qwen35-mac) | C6 · MLX and Metal | 29.77 GiB | [Weights](https://huggingface.co/RishTheFish/Qwen4-35B-A3B-C6-Mac) · [Results](https://github.com/RishTheFish21/qwen35-mac/blob/main/RESULTS.md) · [Test your Mac](https://github.com/RishTheFish21/qwen35-mac/blob/main/CONTRIBUTING.md) |

File sizes exclude optional drafts. GB uses decimal units and GiB uses powers of two. The measurements below come from a 24 GB M5 MacBook Air. The projects use different workloads, so their token rates cannot be ranked directly.

## [Muse Glimmer 1.5 30B Mixed](https://github.com/RishTheFish21/muse-mac)

A single text GGUF assembled from three quantizations. Use it directly in a Muse-compatible runtime or try the Mac app. Meta’s optional DFlash-2 draft adds 1.88 GB.

For the solo launcher, allow 10.50 GiB available at startup. With DFlash-2 the server peaked at 12.43 GiB on our Mac.

With the draft, median decode was 6.72 tokens/s across 24 chat tasks. In a separate 320-question CommonsenseQA check, Mixed scored 77.50% and Meta BF16 scored 79.38%.

[Install](https://github.com/RishTheFish21/muse-mac#install) · [Releases](https://github.com/RishTheFish21/muse-mac/releases) · [Issues](https://github.com/RishTheFish21/muse-mac/issues)

## [Qwen4-35B-A3B C6](https://github.com/RishTheFish21/qwen35-mac)

A Mac runtime that streams weights from SSD. Mixed precision and a cache for recently used experts help a larger set of weights fit in limited unified memory.

For the small chat workspace, allow 7.375 GiB available at startup. The rest of the weights can stay on disk.

On the same external SSD, a 128-token reply took 69 seconds with C6 and 778 seconds with the original BF16 weights. A separate short test with internal SSD staging and expert caching reached 13.38 tokens/s.

[Install](https://github.com/RishTheFish21/qwen35-mac#install) · [Releases](https://github.com/RishTheFish21/qwen35-mac/releases) · [Issues](https://github.com/RishTheFish21/qwen35-mac/issues)

## Help test a model

We especially need reports from 16 GB and 24 GB Macs. Every M-series Mac is welcome. Use the test link for your model, review the local report and share only what you choose. A failed start helps establish the limits too.

Each model has its own repository, release history and issue tracker. ModelLab is the index. [Add a model](CONTRIBUTING.md) · [Catalog license](LICENSE)
