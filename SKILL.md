---
name: enum4linux-ng
description: "SMB/Samba/AD/LDAP/NetBIOS enumeration: users, shares, groups, OS, password policy, RID brute, printers, services, with NTLM/Kerberos/local-auth and JSON/YAML output"
requires: {}
requires_approval: false
requires_root: never
category: to-do
---

Enumerate Windows, Samba, and Active Directory targets via SMB, RPC, LDAP, and NetBIOS.
Wraps Samba's nmblookup/net/rpcclient/smbclient plus impacket/ldap3. Returns users,
shares, groups, OS info, password policy, RID-cycled accounts, printers, services.

## Parameters
- `target` (required, string) — target IP address or hostname
- `action` (optional, string, default: "all") — enumeration scope. Accepts a single value or comma/space-separated list. Valid: "all" (-A), "all-no-netbios" (-As), "users" (-U), "shares" (-S), "groups" (-G), "groups-members" (-Gm), "os" (-O), "password-policy" (-P), "rid-brute" (-R), "services" (-C), "ldap" (-L), "printers" (-I), "netbios" (-N)
- `username` (optional, string) — username for authenticated enumeration
- `password` (optional, string) — password for authenticated enumeration
- `nthash` (optional, string) — NTLM hash for pass-the-hash authentication (-H)
- `kerberos_ticket` (optional, string) — path to Kerberos ccache file (-K)
- `local_auth` (optional, boolean, default: false) — use local (non-domain) authentication (--local-auth)
- `workgroup` (optional, string) — workgroup/domain override (-w)
- `detailed` (optional, boolean, default: false) — request detailed user/group info (-d)
- `rid_ranges` (optional, string) — override default RID ranges for -R (e.g. "500-550,1000-1100")
- `shares_file` (optional, string) — path to wordlist for share brute-force (-s)
- `known_users` (optional, string) — comma-separated seed users for SID lookups (-k)
- `output_json` (optional, string) — write JSON output to this path prefix (-oJ)
- `output_yaml` (optional, string) — write YAML output to this path prefix (-oY)
- `output_all` (optional, string) — write both JSON and YAML to this prefix (-oA). Takes precedence over `output_json`/`output_yaml`: if `output_all` is set, those two are ignored.
- `verbose` (optional, boolean, default: false) — verbose output (-v)
- `connect_timeout` (optional, integer) — per-connection timeout in seconds (-t, default 10)
- `timeout` (optional, integer, default: 60) — wall-clock subprocess timeout in seconds

## Returns
Text output from enum4linux-ng including users, shares, groups, OS details, password
policy, and RID-brute results. Truncated with explicit marker if oversized.

## Notes
- Install via `apt install -y enum4linux-ng`. If using pip/pipx, ALSO install Samba runtime deps: `apt install -y smbclient samba-common-bin python3-ldap3 python3-impacket`.
- Without credentials, performs anonymous/null-session enumeration (limited).
- `action` is combinable: `"users,shares,password-policy"` runs `-U -S -P`.
- `workgroup` (-w) is the domain/workgroup override. `detailed` (-d) is the verbose-records flag — these are distinct.
- RID brute (-R) cycles RID values to enumerate all domain users; useful when null sessions hide the user list.
