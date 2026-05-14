import getpass
import locale
import os
import platform
import shutil
import socket
import sys
import time
import uuid

try:
    import pwd
    import grp
except ImportError:
    pwd = None
    grp = None


def get_username():
    return getpass.getuser()


def get_full_name():
    if pwd is None:
        return "unknown"

    try:
        record = pwd.getpwuid(os.getuid())
        full_name = record.pw_gecos.split(",", 1)[0].strip()
        return full_name or "unknown"
    except Exception:
        return "unknown"


def get_home_directory():
    return os.path.expanduser("~")


def get_shell():
    return os.environ.get("SHELL", "unknown")


def get_groups():
    try:
        if grp is not None:
            names = [grp.getgrgid(gid).gr_name for gid in os.getgroups() if gid >= 0]
            return sorted(set(names))
        return [str(gid) for gid in os.getgroups()]
    except Exception:
        return ["unknown"]


def get_hostname():
    try:
        return socket.gethostname()
    except Exception:
        return "unknown"


def get_fqdn():
    try:
        return socket.getfqdn()
    except Exception:
        return "unknown"


def get_local_ips():
    ips = set()
    try:
        hostname = socket.gethostname()
        for res in socket.getaddrinfo(hostname, None):
            ip = res[4][0]
            if ip and not ip.startswith("127.") and ":" not in ip:
                ips.add(ip)
    except Exception:
        pass

    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.settimeout(0.5)
        s.connect(("8.8.8.8", 80))
        ips.add(s.getsockname()[0])
        s.close()
    except Exception:
        pass

    return sorted(ips) or ["127.0.0.1"]


def get_mac_address():
    node = uuid.getnode()
    if (node >> 40) % 2:
        return "unknown"
    return ":".join(f"{(node >> ele) & 0xff:02x}" for ele in range(40, -1, -8))


def get_network_interfaces():
    try:
        if hasattr(socket, "if_nameindex"):
            return [name for _, name in socket.if_nameindex()]
    except Exception:
        pass
    return []


def get_system_info():
    uname = platform.uname()
    return {
        "system": uname.system,
        "node": uname.node,
        "release": uname.release,
        "version": uname.version,
        "machine": uname.machine,
        "processor": uname.processor,
        "platform": platform.platform(),
        "python": platform.python_version(),
    }


def get_hardware_info():
    return {
        "cpu_count": os.cpu_count(),
        "architecture": platform.architecture()[0],
    }


def get_memory_info():
    if hasattr(os, "sysconf"):
        try:
            page_size = os.sysconf("SC_PAGE_SIZE")
            pages = os.sysconf("SC_PHYS_PAGES")
            if page_size and pages:
                total = int(page_size * pages)
                return f"{total // (1024 * 1024)} MB"
        except Exception:
            pass
    return "unknown"


def get_disk_info(path="/"):
    try:
        usage = shutil.disk_usage(path)
        return {
            "total": f"{usage.total // (1024 * 1024 * 1024)} GB",
            "used": f"{usage.used // (1024 * 1024 * 1024)} GB",
            "free": f"{usage.free // (1024 * 1024 * 1024)} GB",
        }
    except Exception:
        return {"total": "unknown", "used": "unknown", "free": "unknown"}


def get_locale_info():
    loc = locale.getlocale()
    return {
        "locale": loc[0] or "unknown",
        "encoding": locale.getpreferredencoding(False) or "unknown",
    }


def get_timezone_info():
    try:
        zone = time.tzname[time.daylight]
        offset = -time.timezone if not time.daylight else -time.altzone
        offset_hours = offset // 3600
        return f"{zone} (UTC{offset_hours:+d})"
    except Exception:
        return "unknown"


def get_environment_summary():
    keys = ["SHELL", "TERM", "EDITOR", "LOGNAME", "PATH", "USER", "HOME"]
    summary = {}
    for key in keys:
        summary[key] = os.environ.get(key, "missing")
    summary["env_count"] = len(os.environ)
    return summary


def parrot_banner():
    return r"""
               .--.
              /    \
     .---.  |  o o |
    / .-"-\ |   ^  |
    | |     ||  '-' |
    | |     | \___/
    | |     |  /|\\
    | |     | / | \\
    \ `-.-' /   |  \\
     `-----'    |   \\
                |    \\
                '-----'

            Keep coding and stay curious!
"""


def allaboutme():
    """Print local system and account details accessible from this machine."""
    print("=== All About Me ===")
    print(f"Username: {get_username()}")
    print(f"Full name: {get_full_name()}")
    print(f"Home directory: {get_home_directory()}")
    print(f"Shell: {get_shell()}")
    print(f"Groups: {', '.join(get_groups())}")
    print(f"Hostname: {get_hostname()}")
    print(f"FQDN: {get_fqdn()}")
    print(f"MAC address: {get_mac_address()}")
    print("IP addresses:")
    for ip in get_local_ips():
        print(f"  - {ip}")
    interfaces = get_network_interfaces()
    if interfaces:
        print("Network interfaces:")
        for interface in interfaces:
            print(f"  - {interface}")

    print("\nSystem info:")
    for key, value in get_system_info().items():
        print(f"  {key}: {value}")

    print("\nHardware info:")
    for key, value in get_hardware_info().items():
        print(f"  {key}: {value}")
    print(f"  memory_total: {get_memory_info()}")

    print("\nDisk usage (/):")
    for key, value in get_disk_info().items():
        print(f"  {key}: {value}")

    print("\nLocale/time:")
    for key, value in get_locale_info().items():
        print(f"  {key}: {value}")
    print(f"  timezone: {get_timezone_info()}")

    print("\nEnvironment summary:")
    for key, value in get_environment_summary().items():
        print(f"  {key}: {value}")

    print(f"\nCurrent working directory: {os.getcwd()}")
    print("\n" + parrot_banner())
    print("====================")


if __name__ == "__main__":
    allaboutme()
