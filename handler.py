import subprocess

from modules.log_bridge import log_error


_ACTION_FLAGS = {
    "all": "-A",
    "all-no-netbios": "-As",
    "users": "-U",
    "shares": "-S",
    "groups": "-G",
    "groups-members": "-Gm",
    "os": "-O",
    "password-policy": "-P",
    "rid-brute": "-R",
    "services": "-C",
    "ldap": "-L",
    "printers": "-I",
    "netbios": "-N",
}


def _parse_actions(action):
    if action is None:
        return ["-A"]
    if isinstance(action, list):
        items = action
    else:
        items = [a.strip() for a in str(action).replace(",", " ").split() if a.strip()]
    if not items:
        return ["-A"]
    flags = []
    unknown = []
    for item in items:
        flag = _ACTION_FLAGS.get(item.lower())
        if flag is None:
            unknown.append(item)
        elif flag not in flags:
            flags.append(flag)
    if unknown:
        raise ValueError(f"unknown action(s): {', '.join(unknown)}")
    return flags


def handle_enum4linux_ng(args):
    target = args.get("target", "")
    if not target:
        return "Error: 'target' parameter is required"

    action = args.get("action", "all")
    username = args.get("username", "")
    password = args.get("password", "")
    nthash = args.get("nthash", "")
    kerberos_ticket = args.get("kerberos_ticket", "")
    local_auth = args.get("local_auth", False)
    workgroup = args.get("workgroup", "")
    detailed = args.get("detailed", False)
    rid_ranges = args.get("rid_ranges", "")
    shares_file = args.get("shares_file", "")
    known_users = args.get("known_users", "")
    output_json = args.get("output_json", "")
    output_yaml = args.get("output_yaml", "")
    output_all = args.get("output_all", "")
    verbose = args.get("verbose", False)
    connect_timeout = args.get("connect_timeout", None)
    timeout = args.get("timeout", 60)

    try:
        wall_timeout = max(30, int(timeout))
    except (TypeError, ValueError):
        return f"Error: 'timeout' must be an integer (got {timeout!r})"

    if connect_timeout is not None and connect_timeout != "":
        try:
            connect_timeout = int(connect_timeout)
        except (TypeError, ValueError):
            return f"Error: 'connect_timeout' must be an integer (got {connect_timeout!r})"
    else:
        connect_timeout = None

    try:
        action_flags = _parse_actions(action)
    except ValueError as e:
        return f"Error: {e}"

    cmd = ["enum4linux-ng", target] + action_flags

    if username:
        cmd.extend(["-u", str(username)])
    if password:
        cmd.extend(["-p", str(password)])
    if nthash:
        cmd.extend(["-H", str(nthash)])
    if kerberos_ticket:
        cmd.extend(["-K", str(kerberos_ticket)])
    if local_auth:
        cmd.append("--local-auth")
    if workgroup:
        cmd.extend(["-w", str(workgroup)])
    if detailed:
        cmd.append("-d")
    if rid_ranges:
        cmd.extend(["-r", str(rid_ranges)])
    if shares_file:
        cmd.extend(["-s", str(shares_file)])
    if known_users:
        cmd.extend(["-k", str(known_users)])
    if output_all:
        cmd.extend(["-oA", str(output_all)])
    else:
        if output_json:
            cmd.extend(["-oJ", str(output_json)])
        if output_yaml:
            cmd.extend(["-oY", str(output_yaml)])
    if verbose:
        cmd.append("-v")
    if connect_timeout is not None:
        cmd.extend(["-t", str(connect_timeout)])

    try:
        result = subprocess.run(
            cmd,
            shell=False,
            capture_output=True,
            text=True,
            timeout=wall_timeout,
        )
        stdout = (result.stdout or "").strip()
        stderr = (result.stderr or "").strip()

        if not stdout:
            if stderr:
                return f"No output from enum4linux-ng. Error: {stderr}"
            return "No results. Target may not be running SMB."

        body = stdout
        if stderr:
            body += f"\n\n[stderr]\n{stderr}"

        limit = 8000
        if len(body) > limit:
            remaining = len(body) - limit
            body = body[:limit] + f"\n... [truncated, {remaining} more bytes]"
        return body
    except subprocess.TimeoutExpired:
        return f"Error: enum4linux-ng timed out after {wall_timeout} seconds."
    except FileNotFoundError:
        return "Error: enum4linux-ng not found. Install with: sudo apt install -y enum4linux-ng"
    except Exception as e:
        log_error("enum4linux-ng handler failed", exception=e, extra={"target": target})
        return f"Error running enum4linux-ng: {e}"
