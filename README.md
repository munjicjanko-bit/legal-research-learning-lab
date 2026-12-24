# Legal Research Learning Lab

<p><img src="assets/check-every-citation-class.png" width="19%" alt="Check Every Citation cover"> <img src="assets/law-research-proposal-kit.png" width="19%" alt="The Law Research Proposal Kit cover"> <img src="assets/first-law-journal-article.png" width="19%" alt="Your First Law Journal Article cover"> <img src="assets/legal-ai-prompt-library.png" width="19%" alt="Legal AI Prompt Library cover"> <img src="assets/conference-abstract-workshop.png" width="19%" alt="The Conference Abstract Workshop cover"></p>

Fifteen fictional decision exercises for legal research, citation checking, AI literacy and academic writing. Five independent free companions, three cases each. No real client files, student work or confidential documents.

| Free companion | Open examples | Interactive exercise |
| --- | --- | --- |
| Legal AI Prompt Library | [Three cases and a printable answer key](legal-ai-prompt-library/README.md) | [Try the exercise](https://www.jankomunjic.com/legal-ai-prompt-library) |
| The Conference Abstract Workshop | [Three cases and a printable answer key](conference-abstract-workshop/README.md) | [Try the exercise](https://www.jankomunjic.com/conference-abstract-workshop) |
| Your First Law Journal Article | [Three cases and a printable answer key](first-law-journal-article/README.md) | [Try the exercise](https://www.jankomunjic.com/first-law-journal-article) |
| The Law Research Proposal Kit | [Three cases and a printable answer key](law-research-proposal-kit/README.md) | [Try the exercise](https://www.jankomunjic.com/law-research-proposal-kit) |
| Check Every Citation · Class | [Three cases and a printable answer key](check-every-citation-class/README.md) | [Try the exercise](https://www.jankomunjic.com/check-every-citation-class) |

[Browse all five free interactive exercises and printable worksheets](https://www.jankomunjic.com/legal-research-learning-lab) in the standalone Legal Research Learning Lab.

## Load the cases

```python
import json, pathlib

for path in sorted(pathlib.Path(".").glob("*/cases.jsonl")):
    for line in path.read_text(encoding="utf-8").splitlines():
        case = json.loads(line)
        prompt = {k: case[k] for k in ("record", "question", "option_a", "option_b", "option_c")}
        # keep case["preferred"] and case["rationale"] for scoring only
```

`python scripts/validate_cases.py` checks that every folder holds three well-formed cases with a preferred answer among the three options. The same check runs on each push.

## Data and use

Each folder has a two-page PDF, a Markdown exercise and three JSONL fixtures. Each row contains the product, ID, title, source record, question, three candidate answers, a preferred answer and rationale. For an AI exercise, pass only the record, question and options; exclude the answer and rationale. These fifteen illustrative cases are intentionally labeled and AI-assisted. They have not been calibrated as a human or model benchmark.

[Browse all five configurations on Hugging Face](https://huggingface.co/datasets/JankoMunjic/legal-research-learning-lab). The product pages link to their optional commercial kits. No commercial file is part of this repository.

© 2026 Janko Munjić. Free examples and worksheets: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The paid kits are separately licensed. No individual legal advice.
