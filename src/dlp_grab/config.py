from enum import StrEnum
from dataclasses import dataclass, replace

BrowserCookies = tuple[str, str | None, str | None, str | None]

@dataclass(frozen=True)
class ConfigProfile:
    format: str = "bv*[vcodec^=avc1]+ba[ext=m4a]/b[ext=mp4]"
    merge_output_format: str = "mp4"
    cookies_from_browser: BrowserCookies | None = None


class Profile(StrEnum):
    DEFAULT = "default"
    FIREFOX = "firefox"


PROFILES: dict[Profile, ConfigProfile] = {
    Profile.DEFAULT: ConfigProfile(),
    Profile.FIREFOX: ConfigProfile(
        cookies_from_browser = ("firefox", None, None, None)
    )
}


def resolve_config_profile(profile: str,**overrides) -> ConfigProfile:
    overrides = {
        key: value
        for key, value in overrides.items()
        if value is not None
    }

    return replace(PROFILES[profile], **overrides)