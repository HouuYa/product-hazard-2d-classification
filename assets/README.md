# Figures

Eight figures, each in English (`.en`) and Korean (`.ko`), 16:9.

- `png/`: 1920 × 1080. Drop straight into slides or a video.
- `svg/`: scales without blur, for the web or for editing. Install Noto Sans KR to get the same look.

After changing a code table, redraw both:

```
python scripts/build_figures.py
bash scripts/export_png.sh
```

The order in which to use them is in [docs/story.md](../docs/story.md) and [docs/story_KO.md](../docs/story_KO.md).
