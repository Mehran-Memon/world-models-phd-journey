# Drive-JEPA

**Linhan Wang et al., 2026** · [Paper](https://arxiv.org/abs/2601.22032) · [Code (Apache-2.0)](https://github.com/linhanwang/Drive-JEPA)

> Status: NAVSIM v2 evaluation reproduced with the released weights (no training). The written notes are a draft, not yet checked against the paper.

## In one sentence

Pretrain a video encoder on driving footage by predicting hidden features instead of pixels, then train a planner that learns from many simulated good trajectories as well as the one human trajectory.

## The problem

- Pretraining on driving video had brought only small gains for planning.
- Each scene records one human trajectory, although several would have been fine.

## How it works

1. **Video pretraining.** A ViT encoder starts from V-JEPA 2 and trains on about 330 hours of front-view driving video from three public datasets.
2. **Proposals.** The planner refines 32 candidate trajectories, sampling bird's-eye-view features around each one's waypoints.
3. **Distillation.** Trajectories that score well in a simulator act as extra teachers beside the human one.
4. **Selection.** A learned scorer picks one, with a term that favours consistency with the previous frame.

**Worth noticing:** as I understand it, JEPA is used for pretraining only. The paper doesn't describe imagining future states while driving, so this is a planner built on world-model *features*, not one that plans inside a world model. To be confirmed in the code.

## Key results

| Benchmark | Metric | Published | Mine |
|---|---|---|---|
| NAVSIM v1 | PDMS | 93.3 | |
| NAVSIM v2 (navtest, 12,146 scenes) | EPDMS\* | 87.8 | 87.79 |

NAVSIM scores a planned trajectory with a simulator, but the planner's choices don't change what it sees next. It is not a full closed-loop test.

### NAVSIM v2 breakdown

| Metric | Published | Mine |
|---|---|---|
| No at-fault collision | 98.4 | 98.41 |
| Drivable area | 98.6 | 98.58 |
| Driving direction | 99.1 | 99.07 |
| Traffic lights | 99.8 | 99.83 |
| Ego progress | 88.4 | 88.38 |
| Time to collision | 97.8 | 97.83 |
| Lane keeping | 97.6 | 97.59 |
| History comfort | 97.9 | 97.86 |
| Extended comfort | 84.8 | 84.75 |
| EPDMS\* | 87.8 | 87.79 |

The published breakdown is taken from the Drive-JEPA ViT-L row in the [WA-JEPA paper](https://arxiv.org/abs/2608.20974), which labels this score EPDMS\*: the version computed by the earlier evaluator, before the human-reference filter reaches the final score. Compare it only with other EPDMS\* values.

## What I ran

- Setting: perception-based agent, NAVSIM v2, `train_test_split=navtest`, `agent.config.latent=False`
- Command: see below
- Commit: `548bb8215e3aae18e162a0f12f1ba83b4d3eb57e`
- Checkpoint: `drive_jepa_perception_based_agent_vitl_v2.ckpt` (SHA-256: `740335c800e248598949c2f3c70700da79fe52f5fdc282b887d08fe112d30d05`)
- Hardware and time: one RTX 4090; 1 hour 44 minutes, 23 December 2026
- Output: 12,146 of 12,146 scenes valid; the per-scene CSV is kept locally

```bash
python3 -u navsim/planning/script/run_pdm_score_sequential.py \
  train_test_split=navtest \
  navsim_log_path="$OPENSCENE_DATA_ROOT/navsim_logs/test" \
  sensor_blobs_path="$OPENSCENE_DATA_ROOT/sensor_blobs/test/test" \
  agent=drive_jepa_perception_based_agent \
  agent.config.latent=False \
  worker=single_machine_thread_pool \
  worker.max_workers=1 \
  worker.use_process_pool=false \
  agent.checkpoint_path="$NAVSIM_EXP_ROOT/Drive-JEPA-cache/drive_jepa_perception_based_agent_vitl_v2.ckpt" \
  metric_cache_path="$NAVSIM_EXP_ROOT/Drive-JEPA-cache/metric_cache_v2" \
  experiment_name=drive_jepa_full_navtest
```

To summarise the output and list the worst scenes:

```bash
python scripts/summarize_navsim.py path/to/results.csv --worst 20
```

## What it assumes, and where it could break

- A high average can hide a small number of serious failures, so I want to study the lowest-scoring scenes.

## Questions I still have

- How much of the gain comes from the video pretraining, and how much from the simulated teachers?
