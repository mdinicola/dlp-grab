# dlp-grab

> [!IMPORTANT]
> **Project discontinued**: Originally conceived to simplify yt-dlp downloads through reusable profiles and configurable defaults. 
> 
> Further investigation revealed that yt-dlp's native configuration files and aliases already meet these requirements.

---

A Python CLI wrapper for yt-dlp that simplifies video downloads using preset format options.

## Requirements

- deno
- uv

## Usage

### Default

`uv run dlp-grab -u {video_url}`

### Multiple Videos

`uv run dlp-grab -u {video_url} -u {another_video_url}`

### Use Firefox Session Cookies for Authenticated Video Services

`uv run dlp-grab -p firefox -u {video_url}`

## Options List 

```
Usage: dlp-grab [OPTIONS]

╭─ Options ───────────────────────────────────────────────────────────────────────────────────────────────────────╮
│ *  --url                  -u      <list[str]>  Url to download. Can be listed multiple times to download more   │
│                                                than one video at a time.                                        │
│                                                [required]                                                       │
│    --profile              -p      <str>        Config profile to use [default: default]                         │
│    --format               -f      <str>        Format to use for downloading                                    │
│    --merge-output-format  -m      <str>        Format for the downloaded file                                   │
│    --help                         <bool>       Show this message and exit.                                      │
╰─────────────────────────────────────────────────────────────────────────────────────────────────────────────────╯
```