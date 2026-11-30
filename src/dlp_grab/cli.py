from pathlib import Path
import argparse
import yt_dlp

def parse_args() -> argparse.Namespace:
  parser = argparse.ArgumentParser()
  parser.add_argument("url", help="The url of the video to download")

  return parser.parse_args()

def main() -> None:
    args = parse_args()

    project_root = next(
        p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').exists()
    )

    output_dir = project_root / 'output'
    url = args.url

    ydl_opts = {
        "paths": { "home": str(output_dir) },
        "format": "bv*[vcodec^=avc1]+ba[ext=m4a]/b[ext=mp4]",
    }

    print(f"Downloading {url} to {output_dir}")

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        exit_code = ydl.download([url])

    if exit_code == 0:
        print("Download complete!")
    else:
        print(f"Download failed with exit code: {exit_code}")

if __name__ == "__main__":
  main()