from pathlib import Path
from typing import Annotated
import typer
import yt_dlp

from .config import resolve_config_profile

app = typer.Typer(add_completion=False)

@app.command()
def main(
    url: Annotated[
        list[str], typer.Option("--url", "-u", help="Url to download. Can be listed multiple times to download more than one video at a time.")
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

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download(url)
        typer.secho("Download complete!", fg=typer.colors.GREEN, bold=True)
    except (KeyboardInterrupt, typer.Exit):
        raise
    except Exception as e:
        error_msg = "Download Failed"
        typer.secho(f"Error: {error_msg}", fg=typer.colors.RED, err=True)
        raise typer.Exit(code=1)

if __name__ == "__main__":
  app()