from pathlib import Path
from typing import Annotated
import typer
import yt_dlp

from .config import resolve_config_profile

app = typer.Typer(add_completion=False)

@app.command()
def main(
    url: Annotated[
        str, typer.Option("--url", "-u", help="Url to download")
    ],
    profile: Annotated[
        str, typer.Option("--profile", "-p", help="Config profile to use")
    ] = "default",
    format: Annotated[
        str, typer.Option("--format", "-f", help="Format to use for downloading")
    ] = None,
    merge_output_format: Annotated[
        str, typer.Option("--merge-output-format", "-m", help="Format for the downloaded file")
    ] = None,
) -> None:
    
    config = resolve_config_profile(profile, format=format, merge_output_format=merge_output_format)

    project_root = next(
        p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').exists()
    )

    output_dir = project_root / 'output'

    ydl_opts = {
        "paths": { "home": str(output_dir) },
        "format": config.format,
        "merge_output_format": config.merge_output_format
    }

    if config.cookies_from_browser is not None:
        ydl_opts["cookiesfrombrowser"] = config.cookies_from_browser 

    print(f"Downloading {url} to {output_dir}")

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        exit_code = ydl.download([url])

    if exit_code == 0:
        print("Download complete!")
    else:
        print(f"Download failed with exit code: {exit_code}")

if __name__ == "__main__":
  app()