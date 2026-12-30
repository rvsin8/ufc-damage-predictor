# UFC video overlay experiment (archived prototype)

This is an early OpenCV/Ultralytics experiment that overlays heuristic bounding boxes, event counters and an internal state score on local combat-sports footage.

**Not a validated damage, injury, scoring or win-probability predictor.** The source uses distance-based event heuristics and skin-color comparisons for identity reassignment; neither has been shown reliable or fair. The original footage, trained detector weights, labeled evaluation data and reproducible environment are absent. No performance or clinical claims are supported. There is no live prediction service.

## Source archive

- `src/main.py`: local video-processing prototype.
- `src/strike_detection.py`, `src/damage_model.py`, `src/predictor.py`: experimental heuristic source, not calibrated models.
- `src/dashboard_renderer.py`: legacy visualization.

The source is retained for historical learning. No new inference, footage acquisition, or model improvement was performed. A standard-library syntax check is possible without importing dependencies, acquiring footage or running inference:

```sh
python -B -c 'import ast,pathlib; files=sorted(pathlib.Path("src").glob("*.py")); [ast.parse(p.read_text()) for p in files]; print(f"{len(files)} source files parsed (syntax only)")'
```

An actual runtime and evaluation are not established. Do not use the scores to assess physical harm, officiate, make medical decisions, or guide betting.
