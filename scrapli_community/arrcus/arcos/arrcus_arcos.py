"""scrapli_community.arrcus.arcos.arrcus_arcos

Arrcus ArcOS is a modern, cloud-native Network Operating System (NOS)
designed for high-performance routing and switching platforms.

ArcOS uses a CLI similar to traditional network operating systems with
privilege levels for exec and configuration modes.

Prompt patterns:
- Privilege exec: hostname# or hostname>
- Configuration: hostname(config)# or hostname(config-xxx)#
"""

from scrapli.driver.network.base_driver import PrivilegeLevel

from scrapli_community.arrcus.arcos.async_driver import (
    default_async_on_close,
    default_async_on_open,
)
from scrapli_community.arrcus.arcos.sync_driver import (
    default_sync_on_close,
    default_sync_on_open,
)

DEFAULT_PRIVILEGE_LEVELS = {
    "privilege_exec": (
        PrivilegeLevel(
            # ArcOS prompts are customizable via 'system cli oper-prompt'
            # Default: hostname# or hostname>
            # Custom example: root:LAB:Arrcus-TA-standalone:exec>
            # Pattern matches any line ending with # or > (but not config mode)
            pattern=r"^[^\r\n\(]+[#>]\s*$",
            name="privilege_exec",
            previous_priv="",
            deescalate="",
            escalate="",
            escalate_auth=False,
            escalate_prompt="",
        )
    ),
    "configuration": (
        PrivilegeLevel(
            # Config prompt customizable via 'system cli config-prompt'
            # Default: hostname(config)# or hostname(config-xxx)#
            # Custom example: root@Arrcus-TA-standalone(config)#
            # Pattern matches lines with (config...) ending with #
            pattern=r"^[^\r\n]+\(config[^\)]*\)[#>]\s*$",
            name="configuration",
            previous_priv="privilege_exec",
            deescalate="exit",
            escalate="configure terminal",
            escalate_auth=False,
            escalate_prompt="",
        )
    ),
}

SCRAPLI_PLATFORM = {
    "driver_type": "network",
    "defaults": {
        "privilege_levels": DEFAULT_PRIVILEGE_LEVELS,
        "default_desired_privilege_level": "privilege_exec",
        "sync_on_open": default_sync_on_open,
        "async_on_open": default_async_on_open,
        "sync_on_close": default_sync_on_close,
        "async_on_close": default_async_on_close,
        "failed_when_contains": [
            "% Invalid input",
            "% Incomplete command",
            "% Unknown command",
            "Error:",
            "error:",
        ],
        "textfsm_platform": "arrcus_arcos",
        "genie_platform": "",
    },
    "variants": {},
}
