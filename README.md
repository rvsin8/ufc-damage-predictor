A computer-vision fight analysis pipeline that takes an input video, tracks both fighters in real time, detects strike events, updates a running “damage/state” model, and overlays a live dashboard (strikes, damage, and win probability) onto the exported annotated video. It uses YOLOv8’s built-in tracking to maintain fighter identities across frames, with a skin-tone signature fallback to keep “Fighter A/B” consistent when tracking IDs drift. 

Core features
Person detection + tracking: YOLOv8 track() to follow fighters frame-to-frame (with filtering to keep full-body detections). 

Identity stabilization: assigns “A vs B” using early-frame left/right + a skin signature heuristic for reassignment later. 

Strike detection + scoring: custom StrikeDetector infers attacker and damage; updates each fighter’s state (landed strikes, damage taken). 

Live overlay dashboard: renders fighter stats and a computed win probability every frame, then writes to an MP4 output. 

