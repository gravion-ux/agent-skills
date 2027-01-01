---
name: router-video-audio
description: Route work in the Video and audio production domain to the right leaf skill. Use when a task clearly belongs to video-audio.
license: MIT
metadata:
  domain: video-audio
  tags: router, routing, video-audio
  triggers: route a video-audio task; which video-audio skill should I use
---

# Video and audio production router

## Purpose

List every leaf skill in the video-audio domain and say when to prefer each one, so the master skill can pick a chain without loading the whole catalogue.

## When to use

Use when the task is clearly inside video-audio and the master skill needs the structural neighbours of a shortlisted skill.

## When NOT to use

Do not use this for a still image; use image-visual instead.

## Inputs required

- The source material and the target duration
- The format, the channels and the captions
- The rights and the music licensing constraints

## Procedure

1. Read the task and the domain framing above.
2. Scan the skill table below and shortlist at most five candidates.
3. Drop any candidate whose When NOT to use clause rules it out.
4. Order the survivors from most specific to most general.
5. Recommend one primary skill and at most three supporting skills.

## Output contract

An edited audio or video file with a transcript or caption track and the source list.

## Validation checklist

- [ ] The audio is intelligible at normal volume
- [ ] Captions or a transcript are attached
- [ ] Every clip is licensed

## Safety notes

Never publish audio or footage of a person without consent, and never strip attribution from licensed media.

## Related skills

- `master`

## Skills in this domain

| Skill | Use when |
|---|---|
| `add-a-lower-third-and-branding` | Use when the user wants titles, names and marks placed on a finished video. |
| `add-subtitles-and-captions` | Use when the user wants captions on a finished video. |
| `build-a-subtitle-file-for-a-video` | Use when the user needs a caption file that matches a finished edit. |
| `check-a-video-for-accessibility` | Use when the user wants a finished video checked before it is published. |
| `clean-up-audio-noise` | Use when the user wants a noisy recording to sound usable. |
| `compress-a-video-for-web-delivery` | Use when the user wants a video file that loads quickly without visible damage. |
| `create-a-podcast-episode-plan` | Use when the user wants to outline an episode before recording it. |
| `create-a-thumbnail-for-a-video` | Use when the user needs a still image that represents a video in a list. |
| `cut-a-video-to-a-tight-timeline` | Use when the user wants a long recording trimmed to its essential moments. |
| `design-a-background-music-bed` | Use when the user wants music placed under a longer piece of video. |
| `edit-a-podcast-episode` | Use when the user has a raw podcast recording that needs to become an episode. |
| `mix-audio-levels-for-speech-and-music` | Use when the user wants dialogue and a music bed balanced in one mix. |
| `plan-a-live-stream-run-of-show` | Use when the user wants to run a live broadcast without gaps or confusion. |
| `plan-a-screencast-recording` | Use when the user wants to record a software walkthrough. |
| `plan-a-video-edit` | Use when the user wants to plan how a source recording becomes a finished edit. |
| `record-a-demo-video` | Use when the user wants to capture a product demo for publishing. |
| `record-a-voiceover-cleanly` | Use when the user wants to capture a clean voice track for a video or podcast. |
| `script-a-short-form-product-reel` | Use when the user wants a short vertical video that shows a tool or project working and earns saves, shares and comments. |
| `storyboard-a-short-video` | Use when the user wants a visual plan for a short piece of video. |
| `write-a-shot-list-for-a-product-film` | Use when the user needs a shot list for a filmed product piece. |
| `write-a-video-description-and-metadata` | Use when the user needs the publishing details that sit beside a finished video. |
| `write-a-video-script` | Use when the user wants a script for a video of a known length. |
| `write-a-voiceover-script` | Use when the user needs words for a voiceover track on existing footage. |
