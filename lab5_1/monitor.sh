#!/bin/bash
set -eu
server=192.168.77.10
dev=$(ip route get "$server" | awk '/dev/ {for(i=1;i<=NF;i++) if($i=="dev"){print $(i+1);exit}}')
for i in {1..60}; do
    if ping -q -c 1 -W 1 "$server" >/dev/null 2>&1; then break; fi
    sleep 1
done
echo "$ ip route get $server"
ip route get "$server"
echo "$ tcpdump -ni $dev -c 4 icmp"
timeout 8 tcpdump -nn -t -i "$dev" -c 4 "icmp and host $server" > /tmp/icmp.log 2>/dev/null &
pid=$!
sleep 1
echo "$ ping -c 2 $server"
ping -c 2 "$server"
wait "$pid" || true
cat /tmp/icmp.log
echo "$ tracepath -n $server"
timeout 10 tracepath -n "$server"
