# Textbook Outline (`outline.md`)

*LLM Co-Authors: Use this outline to track what is covered in each chapter. When a chapter is finished, update its status from `[Planned]` to `[Drafted]` or `[Reviewed]`. Only list a `.qmd` file in `_quarto.yml` AFTER creating the file.*

## Preface
* **Preface** (`index.qmd`) `[Drafted]`
  * Book roadmap, specialty breakdown, and defensive-only ethical scope.

## Part I: Cybersecurity Foundations & Competition Mastery
* **Chapter 1: How CyberPatriot Works & The Defender's Mindset** (`chapters/chapter-01.qmd`) `[Drafted]`
  * Network Security Challenge vs. Cisco Networking Challenge, scoring engine mechanics, season tiers (Round 1, Round 2, State, Semifinals, National Finals), ethical rules, and the 4-hour team workflow.
* **Chapter 2: Core Cybersecurity Principles** (`chapters/chapter-02.qmd`) `[Drafted]`
  * CIA Triad, Principle of Least Privilege, Defense in Depth, AAA framework, cryptography basics (hashing, symmetric, asymmetric), attack surface reduction, and translating a README into a hardening plan.
* **Chapter 3: Digital Forensics & Incident Investigation** (`chapters/chapter-03.qmd`) `[Drafted]`
  * Forensics-first workflow, decoding obfuscation (Base64, Base32, Hex, ROT13), Windows and Linux artifact hunting, log analysis, file metadata/steganography, and persistence triage.

## Part II: Specialty 1 — Windows Desktop & Windows Server
* **Chapter 4: Windows Architecture, Users, and Access Control** (`chapters/windows/users-access.qmd`) `[Planned]`
  * Local users and groups (`lusrmgr.msc`, `net user`, PowerShell), NTFS & share permissions, UAC, blank/weak passwords, and eliminating unauthorized accounts/admins safely.
* **Chapter 5: Local Security Policy, Group Policy, and Auditing** (`chapters/windows/gpo-auditing.qmd`) `[Planned]`
  * Configuring `secpol.msc`, `gpedit.msc`, and `auditpol`: password complexity, reversible encryption, lockout threshold/duration, CTRL+ALT+DEL, User Rights Assignment, Security Options, and Event Viewer auditing.
* **Chapter 6: Windows Services, Firewall, Updates, and Malware Removal** (`chapters/windows/services-firewall-malware.qmd`) `[Planned]`
  * Auditing services (`services.msc`, IIS/W3SVC, RDP/Remote Assistance), Windows Defender Firewall, Windows & third-party app updates, Task Scheduler, prohibited software/media, and backdoor removal (Netcat, Tini, RATs).
* **Chapter 7: Windows Server Hardening & Niche Windows Vulnerabilities** (`chapters/windows/server-roles-and-niche.qmd`) `[Planned]`
  * Active Directory Users & Computers, `gpmc.msc`, SMB signing & disabling SMBv1, hidden `$` shares, IIS, DNS, RDP NLA, plus Semifinals/Finals niche Windows vulnerabilities (WMI, IFEO, LSA, weak service ACLs, Kerberos/AD hardening).

## Part III: Specialty 2 — Linux Administration & Hardening
* **Chapter 8: Linux Fundamentals, Filesystem, and Permissions** (`chapters/chapter-08.qmd`) `[Drafted]`
  * Ubuntu vs. Linux Mint vs. Debian differences, filesystem layout, `/etc/shadow` & `/etc/gshadow` permissions, SUID/SGID/sticky bits, POSIX ACLs, CLI user/group auditing, and fast Linux forensics (`lsblk`, `dmidecode`, `find` baselining, hashes).
* **Chapter 9: Linux Account, PAM, Sudo, and Login Security** (`chapters/chapter-09.qmd`) `[Drafted]`
  * `/etc/login.defs` (password aging, `UMASK`, `DEFAULT_HOME`), PAM hardening (`nullok`, `pam_pwquality`, `yescrypt` + upgrading legacy `$1$`/DES hashes in `/etc/shadow`, `pam_faillock`), `/etc/sudoers.d/` auditing, and LightDM/GDM3 guest disablement.
* **Chapter 10: Updates, Services, Firewall, Kernel Hardening, and Malware Hunting** (`chapters/chapter-10.qmd`) `[Drafted]`
  * Automatic daily/security updates, targeted patching, purging prohibited software + `autoremove`, `systemctl` & `ss -tulpn`, `ufw`, full `sysctl` network & kernel hardening, and hunting cron/netcat/`systemd`/rootkit persistence.
* **Chapter 11: Securing Critical Linux Services & Master Vulnerability Reference** (`chapters/chapter-11.qmd`) `[Drafted]`
  * Hardening OpenSSH, VSFTPD (including SSL & root perms), Apache2, Nginx, PHP, Samba, MySQL/MariaDB, and Firefox; full Common Vulnerabilities Quick-Reference Table (Terminal & UI fixes); and the 7-category Super-Niche Semifinals/Finals Compendium.

## Part IV: Specialty 3 — Cisco Networking & Packet Tracer
* **Chapter 12: Networking Foundations & The OSI / TCP-IP Models** (`chapters/cisco/osi-tcpip.qmd`) `[Planned]`
  * Encapsulation, Ethernet switching, ARP, TCP vs. UDP, common ports/protocols, and Layer 1–7 fault isolation.
* **Chapter 13: IPv4, IPv6, and Subnetting Mastery** (`chapters/cisco/subnetting.qmd`) `[Planned]`
  * Binary conversion, CIDR notation, rapid VLSM subnetting under competition time pressure, private/special ranges, and IPv6 addressing for NetAcad quizzes.
* **Chapter 14: Cisco IOS Configuration & Device Hardening** (`chapters/cisco/ios-hardening.qmd`) `[Planned]`
  * IOS modes in Packet Tracer, securing console/VTY lines, SSH, encrypted passwords, MOTD banners, VLANs, trunking, Port Security, BPDU Guard, and DHCP Snooping.
* **Chapter 15: Routing, ACLs, NAT, and Troubleshooting in Packet Tracer** (`chapters/cisco/routing-acls-nat.qmd`) `[Planned]`
  * Static routing, OSPF basics, Standard and Extended ACLs, NAT/PAT, and systematic Packet Tracer troubleshooting drills.

## Part V: National Finals & Anti-Red-Team Defense
* **Chapter 16: National Finals Format, Multi-OS Strategy (Incl. AlmaLinux), and Injects** (`chapters/nationals/finals-format-and-strategy.qmd`) `[Planned]`
  * Scaling to 6–7 simultaneous images, AlmaLinux/RHEL hardening essentials (`dnf`, `firewalld`, `SELinux`, `rpm -Va`, `authselect`), timeboxing Cisco physical/scavenger components, and writing high-scoring business/IR injects.
* **Chapter 17: Anti-Red-Team Defense & Surviving Live Attacks** (`chapters/nationals/anti-red-team-defense.qmd`) `[Drafted]`
  * First 15 Minutes containment playbook, default-deny egress filtering, breaking password-reset loops and service sabotage, hunting WMI/IFEO/LSA/`AdminSDHolder`/PAM/`ld.so.preload`/raw-firewall persistence, and live-hunt commands.

## Appendices
* **Appendix A: Legal Tools, Utilities, and Rules-Compliant Scripting Guide** (`appendices/legal-tools-and-scripts.qmd`) `[Drafted]`
  * Online Rounds vs. National Finals rules matrix, Living-off-the-Land native tools, niche legal public utilities (Sysinternals, LGPO, System Informer, Everything, Lynis, `pspy`, `debsums`, `auditd`, `AIDE`), read-only audit script blueprints, and memorizable Nationals live one-liners.
* **Appendix B: Printable Round-Day Master Checklists** (`appendices/master-checklists.qmd`) `[Planned]`
  * Condensed, rules-compliant (non-script) printed checklists for Windows, Ubuntu/Mint/Debian, AlmaLinux, and Cisco Packet Tracer.
