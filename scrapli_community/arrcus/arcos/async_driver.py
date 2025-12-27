"""scrapli_community.arrcus.arcos.async_driver"""

from scrapli.driver import AsyncNetworkDriver


async def default_async_on_open(conn: AsyncNetworkDriver) -> None:
    """
    Async arrcus_arcos default on_open callable

    ArcOS doesn't have Cisco-style privilege levels - users land directly
    at their authorized privilege level (similar to Juniper user classes).

    Args:
        conn: AsyncNetworkDriver object

    Returns:
        N/A

    Raises:
        N/A
    """
    # Disable pager for command output
    # ArcOS uses 'paginate false' instead of 'terminal length 0'
    await conn.send_command(command="paginate false")


async def default_async_on_close(conn: AsyncNetworkDriver) -> None:
    """
    Async arrcus_arcos default on_close callable

    Args:
        conn: AsyncNetworkDriver object

    Returns:
        N/A

    Raises:
        N/A
    """
    # write exit directly to the transport as channel would fail to find the prompt after sending
    # the exit command!
    conn.channel.write(channel_input="exit")
    conn.channel.send_return()
