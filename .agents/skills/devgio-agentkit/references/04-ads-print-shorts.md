# Ads, print, short video and media

Checked 2026-12-09. Platform rules change often: re-check the official page before advising a creator or client.

## Social and ad formats (Meta)
| Placement | Ratio | Typical size |
|---|---|---|
| Facebook and Instagram feed | 4:5 (recommended) or 1:1 | 1080 x 1350 or 1080 x 1080 |
| Stories, Reels | 9:16 | 1080 x 1920 |

9:16 safe zone: keep text, logos and key subjects out of the top ~14%, bottom ~35% and ~6% on each side (Meta ads guide). At 1080 x 1920 that is about 269 px top and 672 px bottom. [V3] Source: [Meta ads guide](https://www.facebook.com/business/ads-guide/update/image/instagram-reels).

## Short-form video craft
- Hook in the first 1 to 2 seconds; one idea per video; captions burned in plus a caption file.
- Show the product or result early; end with one clear action.
- Disclose sponsorships and realistic AI-generated people, voices or events as each platform requires.

## Creator monetization rules (as of Dec 2026)
**YouTube Partner Program** ([official](https://support.google.com/youtube/answer/12843009), [YouTube blog](https://blog.youtube/news-and-events/youtube-partner-program-updates-2027-new-opportunities-earn/)) [V3]
| Item | Until 31 Jan 2027 | From 1 Feb 2027 |
|---|---|---|
| Ads and Premium revenue, new creators | 1,000 subscribers + 4,000 watch hours in 12 months, or 10M Shorts views in 90 days | 1,000 subscribers + 8,000 qualified watch hours in 365 days, or 20M qualified Shorts views in 90 days |
| Fan funding, Shopping | 500 subscribers + 3 uploads in 90 days + 3,000 watch hours in 12 months or 3M Shorts views in 90 days | unchanged |
| Shorts Creator Pool earnings | | 10M qualified Shorts views in 90 days, checked monthly (not an entry rule) |
| Terms | | Accept updated YPP terms in YouTube Studio by 31 Jan 2027 to keep earning from affected features |

Creators already in YPP keep their status; the 2027 entry thresholds apply to new creators. A new "active channel" rule also starts 1 Feb 2027.

**TikTok Creator Rewards Program** ([official](https://www.tiktok.com/creator-academy/article/creator-rewards-program)) [V3 for eligibility]
- Personal account, 18+, at least 10,000 followers, at least 100,000 views in the last 30 days, supported country.
- Videos must be original and at least 1 minute long. Duets, Stitches and sponsored posts do not qualify. Qualified-view details change; check the official page.

## Print specs (US)
| Piece | Trim | Bleed | Notes |
|---|---|---|---|
| Business card | 3.5 x 2 in | 0.125 in each side (file 3.75 x 2.25 in) | Safe area 0.125 in inside trim; 300 dpi; CMYK [V3] |
| Flyer | 8.5 x 11 in | 0.125 in | 300 dpi, CMYK |
| Posters | 11 x 17, 18 x 24, 24 x 36 in | per printer | Ask the printer for its template [V2] |

Export print files as PDF/X with fonts embedded or outlined; images at 300 ppi at final size; rich black only for large areas.

## Media editing and export
- Never overwrite originals. Keep an edit log of each command.
- Web images: AVIF or WebP, with JPEG fallback if needed; responsive sizes; strip GPS metadata unless wanted.
- Video for social: H.264 MP4, loudness about -14 LUFS, captions burned in plus SRT/VTT.
- Useful tools: ffmpeg, ImageMagick or libvips, Squoosh for one-off images.
- Programmatic video: **Remotion** is source-available (free for individuals and companies with up to 3 employees; company license above that). **Hyperframes** (HeyGen, Apache-2.0) renders HTML to video. Check the license before client work.
- Log every stock asset, font and music license for the licensing check (reference 02).
