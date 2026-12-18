# Muse Video 2 (`muse-video-2.0`) — Verified Technical Specifications

> **Verification policy**: Only officially documented specifications are listed as verified below. Real-world behavioral quirks are explicitly tagged `[To verify in real test]` until tested directly by Frank Houbre.

## 1. Core Model Parameters (Verified)
- **Model ID**: `muse-video-2.0` (companion image model: `muse-image-2.0`)
- **Output Resolution**: `720p`
- **Frame Rate**: `24 fps`
- **Clip Duration**: `4` to `30` seconds per generation
- **Supported Aspect Ratios**: `21:9`, `16:9`, `4:3`, `1:1`, `3:4`, `9:16`
- **Native Audio**: Synchronized SFX, ambient soundscapes, and spoken dialogue generated alongside video frames

## 2. Multimodal Inputs (Verified)
- **Reference Images**: Up to **20** reference images (characters, locations, props, style sheets; single image also works as first-frame Image-to-Video)
- **Reference Videos**: Up to **5** reference videos (motion/style/edit conditioning)
- **Reference Audio**: Up to **5** voice or music reference clips
- **Availability Note**: Exact parameter limits and modes exposed may vary between the native Meta Model API, the Muse app, and third-party hosts (e.g., fal.ai, OpenRouter, Layer).

## 3. Generation Modes (Verified)
1. **Create**: Text-to-Video or Image-to-Video (`4s`–`30s`)
2. **Continue**: Video extension via `previous_video`, picking up directly from the last frame
3. **Edit**: Targeted modification of a clip passed in `reference_videos` (camera changes, environment/lighting shifts, object/style swaps)

## 4. Native API Notes (Meta Model API)
- Uses direct HTTP JSON requests (not OpenAI multipart SDK):
  - Create job: `POST /v1/videos`
  - Poll status: `GET /v1/videos/{video_id}` (typical render time: ~1–4 min)
  - Download MP4: `GET /v1/videos/{video_id}/content` (stored 30 days)

## 5. Field Observations & Known Edge Cases
- `[To verify in real test]` Maximum number of cuts inside a single 30s generation before facial/spatial identity starts drifting.
- `[To verify in real test]` Reliability of extreme close-up hand/finger micro-actions without reference images.
- `[To verify in real test]` How strictly `"no music / no score"` suppresses unwanted background soundtrack.
- `[To verify in real test]` Quality preservation across 2+ chained `Continue` calls (`previous_video`).
