#!/bin/sh
# Run on the Linux device, not in Windows PowerShell.
# Usage: sh collect_dm_lock.sh OUTPUT_PARENT [OWNER_PID_OR_TID] [COS_PID] [MONITOR_PID]
# Reads diagnostics and writes files under OUTPUT_PARENT. No debugger or signals.

umask 077
if [ "$#" -lt 1 ] || [ "$#" -gt 4 ]; then
    echo "Usage: sh $0 OUTPUT_PARENT [OWNER_PID_OR_TID] [COS_PID] [MONITOR_PID]" >&2
    exit 2
fi
output_parent=$1
shift
for task_id in "$@"; do
    case "$task_id" in
        ''|*[!0-9]*) echo "Invalid PID/TID: $task_id" >&2; exit 2 ;;
    esac
done
if [ ! -d "$output_parent" ] || [ ! -w "$output_parent" ]; then
    echo "Output parent must be an existing writable directory." >&2
    exit 2
fi
case "$output_parent" in
    /*) ;;
    *) echo "Use an absolute output path." >&2; exit 2 ;;
esac
output_dir=$(mktemp -d "$output_parent/dm-lock.XXXXXX") || exit 1
echo "Saving diagnostics to: $output_dir"

capture() {
    capture_file=$1
    shift
    {
        printf 'command:'
        printf ' %s' "$@"
        printf '\n'
        "$@"
        capture_status=$?
        printf '\nexit_status=%s\n' "$capture_status"
    } > "$capture_file" 2>&1
}

show_cmdline() {
    tr '\000' ' ' < "$1"
}

snapshot_task() {
    snapshot_id=$1
    snapshot_dir=$2
    mkdir -p "$snapshot_dir" || return
    if [ ! -d "/proc/$snapshot_id" ]; then
        echo "Task absent at collection time: $snapshot_id" > "$snapshot_dir/absent.txt"
        return
    fi
    for proc_item in status stat comm wchan stack syscall maps; do
        capture "$snapshot_dir/$proc_item.txt" cat "/proc/$snapshot_id/$proc_item"
    done
    capture "$snapshot_dir/cmdline.txt" show_cmdline "/proc/$snapshot_id/cmdline"
    capture "$snapshot_dir/exe.txt" readlink "/proc/$snapshot_id/exe"
    capture "$snapshot_dir/fd.txt" ls -l "/proc/$snapshot_id/fd"
    # Resolve a TID to its process before enumerating the process's threads.
    task_tgid=$(awk '/^Tgid:/ {print $2; exit}' "/proc/$snapshot_id/status" 2>/dev/null)
    case "$task_tgid" in
        ''|*[!0-9]*) return ;;
    esac
    for thread_dir in /proc/"$task_tgid"/task/[0-9]*; do
        [ -d "$thread_dir" ] || continue
        thread_id=${thread_dir##*/}
        thread_output="$snapshot_dir/threads/$thread_id"
        mkdir -p "$thread_output" || continue
        for thread_item in status stat comm wchan stack syscall; do
            capture "$thread_output/$thread_item.txt" cat "$thread_dir/$thread_item"
        done
    done
}

# Save volatile task evidence first; do not wait for log dumps or network tools.
round=1
while [ "$round" -le 3 ]; do
    round_dir="$output_dir/round-$round"
    mkdir -p "$round_dir" || exit 1
    capture "$round_dir/uptime.txt" cat /proc/uptime
    capture "$round_dir/date.txt" date
    capture "$round_dir/ps.txt" ps
    for task_id in "$@"; do
        snapshot_task "$task_id" "$round_dir/task-$task_id"
    done
    round=$((round + 1))
    if [ "$round" -le 3 ]; then sleep 1; fi
done

capture "$output_dir/uname.txt" uname -a
capture "$output_dir/boot-id.txt" cat /proc/sys/kernel/random/boot_id
capture "$output_dir/meminfo.txt" cat /proc/meminfo
capture "$output_dir/df.txt" df -k "$output_parent"
capture "$output_dir/locks.txt" cat /proc/locks
capture "$output_dir/unix-sockets.txt" cat /proc/net/unix
capture "$output_dir/tcp.txt" cat /proc/net/tcp
capture "$output_dir/tcp6.txt" cat /proc/net/tcp6
capture "$output_dir/udp.txt" cat /proc/net/udp
capture "$output_dir/udp6.txt" cat /proc/net/udp6
capture "$output_dir/sysvipc-sem.txt" cat /proc/sysvipc/sem
capture "$output_dir/dmesg.txt" dmesg
if command -v logread >/dev/null 2>&1; then
    capture "$output_dir/logread.txt" logread
fi
echo "Saved: $output_dir"
echo "Copy this directory off the device before reboot if the output filesystem is volatile."
