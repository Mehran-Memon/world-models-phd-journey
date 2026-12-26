# World Models

**David Ha and Jürgen Schmidhuber, 2018** · [Paper](https://arxiv.org/abs/1803.10122) · [Interactive version](https://worldmodels.github.io/) · [Authors' guide to the experiments](http://blog.otoro.net/2018/06/09/world-models-experiments/)

> Status: paper read. These notes are a draft, not yet checked line by line against the paper.

## In one sentence

An agent can learn a compact model of its environment, practise inside that model, and carry the skill back to the real environment, as long as it doesn't learn to exploit the model's mistakes.

## How it works

| Part | Job | Model | Parameters (CarRacing) | Parameters (VizDoom) |
|---|---|---|---|---|
| V, vision | Compress a 64×64 frame to a small vector *z* | Convolutional VAE | 4,348,547 | 4,446,915 |
| M, memory | Predict the next *z* as a probability distribution | LSTM with a mixture density output | 422,368 | 1,678,785 |
| C, controller | Choose the action from *z* and M's hidden state | One linear layer | 867 | 1,088 |

V and M learn from 10,000 random rollouts, without rewards. C is trained separately with an evolution strategy (CMA-ES), which is practical because C is so small.

## Key results

### CarRacing (average of 100 trials; 900 counts as solved)

| Agent | Published | Mine |
|---|---|---|
| V only | 632 ± 251 | |
| V with a hidden layer in C | 788 ± 141 | |
| V and M (full world model) | 906 ± 21 | |

Adding memory raises the average score and cuts the variation sharply.

### VizDoom: trained entirely in the dream

| Temperature | Score in the dream | Score in the real game |
|---|---|---|
| 0.10 | 2086 ± 140 | 193 ± 58 |
| 0.50 | 2060 ± 277 | 196 ± 50 |
| 1.00 | 1145 ± 690 | 868 ± 511 |
| 1.15 | 918 ± 546 | 1092 ± 556 |
| 1.30 | 732 ± 269 | 753 ± 139 |
| Random policy | | 210 ± 108 |

This is the result I find most interesting. With little randomness, the agent looks excellent in the dream and does no better than random play in the real game. It found a way to move that stopped the imagined monsters from firing. Higher temperature makes the dream less predictable and harder to exploit, but too much makes it too hard to learn in.

## What it assumes, and where it could break

- **Random play covers enough of the world.** That is unlikely in harder environments, where a random policy never reaches the interesting states.
- **What V keeps is what matters.** V is trained without the task reward, so it can keep irrelevant texture and lose details that matter for control.
- **The gap between dream and reality is found only by testing in reality.** Temperature reduces the exploit, but it is a setting to tune, not a warning signal.

## Reproduction plan

1. CarRacing with V only, then with V and M, to see whether memory gives the same improvement.
2. The dream-versus-real gap at a low and a middle temperature.

## Questions I still have

- Could M have signalled that the dream had become unrealistic?
- Does the same exploit appear in newer models that never reconstruct pixels?
