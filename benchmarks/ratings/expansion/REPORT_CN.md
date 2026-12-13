# 评级风险扩样实验

全量包含 64 个情境和 256 篇原文。RG02–RG17 是原批次，RG18–RG65 是新增情境。每个情境有两张只差一个事实的卡，两张卡各写成原因在前和影响在前的两个版本。四类风险各增加 12 个情境。新增情境继续以 S&P Global FY2024 Item 1A 为依据，新增了 8 处可追溯的财报锚点。事实卡上的事件、范围和具体结果属于受控假设。 [SEC 财报](https://www.sec.gov/Archives/edgar/data/64040/000006404025000052/spgi-20241231.htm)

原批次的 192 条请求按原始校验和保留。两个模型各需要新增 576 条请求，即 192 篇新原文各做 W0、W1、H。新增批次没有根据生成结果更新数据或提示词。

| 模型 | 原批次 | 新增批次 | 当前状态 |
|---|---:|---:|---|
| GPT‑4.1 mini，2025‑04‑14 版本 | 192 | 576 | 768 条结果已核对请求哈希，完成检索评分 |
| Qwen3.8‑27B，原 BF16 检查点 | 192 | 576 | 768 条结果已核对请求哈希和运行配置，完成检索评分。Torch 作业 `26457781` |

## 两个模型的同事实检索

检索问题有两个候选，一篇与查询共享事实卡，另一篇来自同一情境但改了一个事实。正确为 1 分，平局为 0.5 分。两种候选采用与查询相反的原文叙述顺序。

| 数据 | 编码器 | 原文 | GPT W0 | GPT W1 | Qwen W0 | Qwen W1 |
|---|---|---:|---:|---:|---:|---:|
| 新增 192 个查询 | TF-IDF | 146 | 126 | 136 | 133 | 138 |
| 新增 192 个查询 | Sentence-BERT | 154 | 128 | 124 | 136 | 144 |
| 全部 256 个查询 | TF-IDF | 185 | 168 | 180 | 172 | 178 |
| 全部 256 个查询 | Sentence-BERT | 212 | 178 | 169 | 183 | 196 |

在新增批次，Sentence-BERT 的 W1 相比原文，GPT 下降 15.6 个百分点，Qwen 下降 5.2 个百分点。按情境重采样的 95% 区间分别为 [−23.4, −7.8] 和 [−12.0, +1.6] 个百分点。GPT 的下降在新增批次重现，Qwen 的区间包含零。TF-IDF 在两个模型上的新增批次差值区间均包含零。TF-IDF 在扩样后的原文集合上拟合词表和 IDF，原 64 个查询的分数可以与旧报告不同。 [GPT 评分](retrieval/summary.json) · [Qwen 评分](qwen/retrieval/summary.json)

RG18-A-D 中，W1 把“只在季末”改成了“主要在季末”，其同事实候选又加入了监测和预期等信息，Sentence-BERT 从选对变成选错。RG21-A-D 则从选错变成选对，但 W1 在描述原本已实现的影响时又加入了可能性的表述。两个案例说明检索表现和事实保真需要分别看。 [逐项检索结果](retrieval/scores.jsonl) · [模型输出](generation/results.jsonl)

## H 的参考事实和叙述顺序

Codex 初审覆盖新增 192 条 H 输出。130 条保留固定参考事实，110 条采用目标顺序，两项同时通过 74 条。影响在前的 96 条中，通过两项的有 19 条。原因在前的 96 条中有 55 条同时通过。独立作者复核和 W0/W1 的逐条事实评分仍待完成。 [H 初审与评分口径](evaluation/azure_h_additions_summary.json)

Qwen 新增 192 条 H 全部与参考句逐字相同，核对时统一了空白字符。参考句本身采用原因在前的顺序，因此 96 条要求原因在前的输出同时通过两项，96 条要求影响在前的输出均保留事实但顺序未达标。RG18-A-I 的来源段落以评级委托增加开头，Qwen 仍以配送中心停运这个原因开头。只检查参考事实时，Qwen 会得到 192/192，顺序检查将其中一半区分出来。 [冻结的顺序标签](evaluation_key.jsonl) · [Qwen 模型输出](qwen/additions/generation/results.jsonl) · [逐字匹配汇总](qwen/generation/run_summary.json)

这组结果可以支持两项具体观察。改写后的同事实检索表现与生成模型及检索编码器有关。固定事实可以完整保留，同时模型仍可能忽略要求模仿的叙述顺序。检索分数衡量候选排名，W0/W1 的事实保真仍需直接核对文本。结果来自一家公司的受控情境和各模型的一套固定提示，结论适用于这组实验条件。

## 复跑

- 校验输入及财报定位。从项目根目录执行 `python3 benchmarks/ratings/expansion/validate.py --item-1a-dir PATH_TO_1A`。可省略财报目录，只核查冻结文件和数据结构。
- Qwen 只运行新增请求。将扩样目录中 `additions` 下的 `passages.jsonl`、`manifest.json` 和 `generation` 输入放入远程工作目录的 `ratings/`，附上本仓库的 `src/` 和原 Qwen CPU 运行脚本。作业 `26457781` 使用 16 个 CPU 核、84 GB 内存和 2 小时 45 分钟的时限。 [原 Qwen 运行说明](../qwen38/README.md)
- 从仓库根目录执行以下命令，核对原批次与新增请求，再用同一套检索评分代码处理两个模型。评分使用固定的 Sentence-BERT 检查点。

```sh
ratings=benchmarks/ratings
expanded="$ratings/expansion"
PYTHONPATH=src python3 "$expanded/combine.py" qwen \
  --baseline "$ratings" \
  --original-results "$ratings/qwen38/generation/results.jsonl" \
  --new-results "$expanded/qwen/additions/generation/results.jsonl" \
  --output "$expanded/qwen/generation"
python3 "$expanded/retrieval/evaluate.py" --benchmark "$expanded" --output "$expanded/retrieval"
python3 "$expanded/retrieval/evaluate.py" --benchmark "$expanded/qwen" --output "$expanded/qwen/retrieval"
```
