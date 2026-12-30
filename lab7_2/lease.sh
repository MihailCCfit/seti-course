#!/bin/bash
set -eu
dev=$(ls /sys/class/net | grep -v '^lo$' | head -1)
if [[ $(hostname) != lab-client || $(cat "/sys/class/net/$dev/address") != 08:00:27:77:10:02 ]]; then
    echo "Only for the isolated Ubuntu lab client" >&2
    exit 1
fi
lease="/run/systemd/netif/leases/$(cat /sys/class/net/$dev/ifindex)"
show() {
    date -u '+%F %T UTC'
    echo "$ ip -4 -br addr show $dev"
    ip -4 -br addr show "$dev"
    if test -f "$lease"; then
        grep -E '^(ADDRESS|SERVER_ADDRESS|NETMASK|LIFETIME|T1|T2)=' "$lease"
    fi
}
echo 'Initial DHCP lease'
show
echo "$ networkctl down $dev"
networkctl down "$dev"
cat >/run/systemd/network/01-lab.network <<EOF
[Match]
Name=$dev

[Network]
DHCP=ipv4
IPv6AcceptRA=no

[DHCPv4]
RapidCommit=no
ClientIdentifier=mac
EOF
sleep 3
ip -br link show "$dev"
ip -4 -br addr show "$dev"
echo "$ networkctl up $dev"
networkctl reload
networkctl up "$dev"
networkctl reconfigure "$dev"
sleep 4
for i in {1..35}; do
    if ip -4 addr show "$dev" | grep -q 'inet ' && test -f "$lease"; then break; fi
    sleep 1
done
show
