---
tool: enum4linux-ng
check: command -v enum4linux-ng >/dev/null 2>&1 && enum4linux-ng -h >/dev/null 2>&1
install: sudo apt-get install -y git python3 smbclient samba-common-bin python3-ldap3 python3-impacket && { [ -d /opt/enum4linux-ng ] || sudo git clone --depth 1 https://github.com/cddmp/enum4linux-ng /opt/enum4linux-ng; } && { sudo git -C /opt/enum4linux-ng reset --hard HEAD 2>/dev/null || true; } && sudo chmod +x /opt/enum4linux-ng/enum4linux-ng.py && sudo rm -f /usr/local/bin/enum4linux-ng && sudo ln -sf /opt/enum4linux-ng/enum4linux-ng.py /usr/local/bin/enum4linux-ng
uninstall: sudo rm -f /usr/local/bin/enum4linux-ng; sudo rm -rf /opt/enum4linux-ng; true
gui: false
timeout: 300
startup_message: "Installing enum4linux-ng from upstream (single Python script, not on PyPI). Pulls in Samba CLIs (smbclient/rpcclient) and Python libs (ldap3, impacket) via apt."
---
