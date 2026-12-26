# World Models: a PhD journey

I am a PhD student learning world models in the open. For each paper I read, I write a summary, try to reproduce something, and record what worked and what didn't.

**Theme:** trustworthy world models. When can we rely on what a model imagines?

## Papers

| Paper | Year | Read | Notes checked against paper | Reproduced |
|---|---|---|---|---|
| [World Models](papers/world-models/) (Ha & Schmidhuber) | 2018 | Yes | Not yet | Planned |
| [Drive-JEPA](papers/drive-jepa/) (Wang et al.) | 2026 | Next | Not yet | NAVSIM v2 evaluation: 87.79 against 87.8 published |
| LeWorldModel (Maes et al.) | 2026 | Next | | |
| When Low Prediction Error Misleads Planning (Min et al.) | 2026 | | | |
| Biased Dreams (Berger et al.) | 2026 | | | |
| DreamerV3 (Hafner et al.) | 2023 | | | |
| PlaNet (Hafner et al.) | 2019 | Background | | |

## How each paper is handled

1. **Read** it and write the summary in my own words.
2. **Run** something: released weights, a small retraining, or one figure.
3. **Compare** my numbers with the published ones, including when they don't match.
4. **Question** it: what does it assume, and where would it break?

Start a new paper by copying [`papers/TEMPLATE.md`](papers/TEMPLATE.md).

## Honesty rules

- A result is "reproduced" only if the command, commit, hardware and output are recorded here.
- Published numbers and my numbers are always in separate columns.
- Some notes are first drafted with AI help. They stay marked as unchecked until I have verified them against the paper.

## What is not in this repo

Datasets, model weights and paper PDFs. Each has its own licence, so I link to the source.

## Corrections

If I got something wrong, please open an issue. That is the point of doing this in public.

## Licence

Code is under the [MIT licence](LICENSE). Notes are under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
