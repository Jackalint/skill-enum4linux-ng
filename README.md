<div align="center">

# `enum4linux-ng`

### Enum4linux-NG

_SMB/Samba/AD/LDAP/NetBIOS enumeration: users, shares, groups, OS, password policy, RID brute, printers, services, with NTLM/Kerberos/local-auth and JSON/YAML output_

[![MITRE ATT&CK](https://img.shields.io/static/v1?label=MITRE+ATT%26CK&message=Discovery&color=457b9d&style=for-the-badge)](https://attack.mitre.org/tactics/TA0007/) ![approval](https://img.shields.io/static/v1?label=approval&message=not+required&color=success&style=for-the-badge) ![root](https://img.shields.io/static/v1?label=root&message=never&color=success&style=for-the-badge)

</div>

---

## Overview

Enumerate Windows, Samba, and Active Directory targets via SMB, RPC, LDAP, and NetBIOS.
Wraps Samba's nmblookup/net/rpcclient/smbclient plus impacket/ldap3. Returns users,
shares, groups, OS info, password policy, RID-cycled accounts, printers, services.

## At a Glance

| Property | Value |
| :--- | :--- |
| **MITRE ATT&CK Tactic** | [Discovery](https://attack.mitre.org/tactics/TA0007/) (`TA0007`) |
| **Requires Approval** | No |
| **Requires Root** | Never |
| **Install Timeout** | `300s` |

## Installation

<details open>
<summary><b>&nbsp;Install</b></summary>

```bash
sudo apt-get install -y git python3 smbclient samba-common-bin python3-ldap3 python3-impacket && { [ -d /opt/enum4linux-ng ] || sudo git clone --depth 1 https://github.com/cddmp/enum4linux-ng /opt/enum4linux-ng; } && { sudo git -C /opt/enum4linux-ng reset --hard HEAD 2>/dev/null || true; } && sudo chmod +x /opt/enum4linux-ng/enum4linux-ng.py && sudo rm -f /usr/local/bin/enum4linux-ng && sudo ln -sf /opt/enum4linux-ng/enum4linux-ng.py /usr/local/bin/enum4linux-ng
```

</details>

<details>
<summary><b>&nbsp;Verify installation</b></summary>

```bash
command -v enum4linux-ng >/dev/null 2>&1 && enum4linux-ng -h >/dev/null 2>&1
```

</details>

<details>
<summary><b>&nbsp;Uninstall</b></summary>

```bash
sudo rm -f /usr/local/bin/enum4linux-ng; sudo rm -rf /opt/enum4linux-ng; true
```

</details>

> [!NOTE]
> Installing enum4linux-ng from upstream (single Python script, not on PyPI). Pulls in Samba CLIs (smbclient/rpcclient) and Python libs (ldap3, impacket) via apt.

## Documentation

| File | Contents |
| :--- | :--- |
| [`SKILL.md`](SKILL.md) | Parameter reference, returns, examples, edge cases |
| [`INSTALL.md`](INSTALL.md) | Install / uninstall pipeline |
| [`handler.py`](handler.py) | Python implementation |

---

<div align="center">

<sub>Part of the <b>OpenWar</b> <code>skills/tools</code> collection</sub>

</div>
