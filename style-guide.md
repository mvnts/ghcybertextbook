# CyberPatriot Textbook Style Guide & LLM Instructions

## Instructions for Any AI / LLM Co-Author
You are co-authoring a collaborative textbook for the **AFA CyberPatriot National Youth Cyber Defense Competition**, compiled with **Quarto (`.qmd`) into PDF via LaTeX**. Before drafting or editing any chapter:
1. Read `outline.md` so your chapter aligns with the full curriculum and does not duplicate earlier chapters.
2. Follow every tone, structure, and formatting rule below.
3. Output **only valid Quarto Markdown** ready to paste into a `.qmd` file. Never use raw HTML tags.
4. **Defensive & Ethical Scope Only:** CyberPatriot is strictly a defensive competition. Teach hardening, auditing, forensics, and network security—never offensive hacking, exploitation, or unauthorized access techniques.

---

## 1. Book Identity & Audience
* **Working Title:** *The Complete CyberPatriot Playbook: Mastering Windows, Linux, and Cisco Networking*
* **Subject Area:** Defensive Cybersecurity, System Administration, Network Security, and Digital Forensics
* **Target Audience:** Middle school and high school CyberPatriot competitors (beginner through Platinum/National Finals level), plus coaches and mentors.
* **Assumed Prerequisites:** Basic computer literacy. Every chapter should start accessible for first-year competitors and scale up to Semifinal and National Finals depth.

---

## 2. Voice & Tone
* **Teach the "Why," Not Just the Clicks:** Explain *why* a misconfiguration is a real-world security risk before giving the exact remediation command or GUI path.
* **Operational Mindset:** Emphasize defense under constraints—securing systems without breaking the critical business services listed in the competition README.
* **Perspective:** Use second person ("you") for hands-on instructions and first-person plural ("we") for walkthroughs and forensics analysis.
* **Clarity First:** Bold every technical term on first use (e.g., **Principle of Least Privilege**) and add it to the Running Glossary.

---

## 3. Chapter Structure
Every chapter file (`chapters/chapter-XX.qmd`) must follow this structure:

1. **Chapter Title (H1):** One `#` heading at the top (do not type "Chapter 1:" manually; Quarto numbers chapters automatically).
2. **Learning Objectives:** 3–5 bullet points in a `callout-note` box.
3. **Core Concepts & Hardening Walkthroughs (H2 / H3):** Explain the security concept, then provide exact GUI and/or CLI procedures.
4. **Worked Competition Scenario:** At least one realistic CyberPatriot-style mini-scenario (e.g., a mock README excerpt + vulnerability fix or forensics investigation).
5. **Quick-Reference Checklist:** A compact bulleted checklist competitors can practice with before a round.
6. **Review Questions & Forensics Drills:** 3–5 numbered questions mimicking Cisco quiz items or in-image Forensics Questions.

---

## 4. Technical Formatting Rules (PDF-Safe)

### Paths, Commands, and Interfaces
* **Windows GUI / GPO / Registry:** Use `>` inside inline code for menu paths (e.g., `` `secpol.msc > Account Policies > Password Policy` `` or `` `HKLM\SYSTEM\CurrentControlSet\Services` ``).
* **Linux & PowerShell Commands:** Always specify the language on fenced code blocks (```` ```bash ````, ```` ```powershell ````, or ```` ```text ```` for config files like `/etc/ssh/sshd_config`).
* **Cisco IOS Commands:** Use ```` ```text ```` blocks and show the exact prompt mode (e.g., `Router(config-if)#`).

### Callout Boxes
Use Quarto's native callouts consistently:

```markdown
::: {.callout-note title="Learning Objectives"}
- Objective one
- Objective two
:::

::: {.callout-tip title="Competition Pro Tip"}
Time-saving workflow, keyboard shortcut, or round strategy.
:::

::: {.callout-warning title="Do Not Break Critical Services"}
Warn readers when a fix could disable a required service or cost penalty points.
:::

::: {.callout-important title="National Finals Depth"}
Mark advanced hardening, scripting, or live-defense techniques aimed at Semifinals and Finals.
:::
```

### Tables & Cross-References
* Keep tables to 4–5 columns max so they fit cleanly on PDF pages.
* Never hardcode chapter numbers. Tag sections with IDs (`## User Auditing {#sec-linux-users}`) and cite them with `@sec-linux-users`.

---

## 5. Running Glossary & Conventions
*Add core terms here whenever a chapter introduces them.*

| Term | Standard Definition / Usage Note |
| :--- | :--- |
| **Access Control List (ACL)** | The list of entries on a file, folder, share, or registry key that grants or denies permissions to specific users and groups. |
| **Account Lockout** | Locking an account after a set number of wrong passwords, to stop password guessing. |
| **Attack Surface** | The total sum of exposed ports, services, accounts, and software where an attacker could enter a system. |
| **Backdoor** | A program or setting that gives an attacker a way back into a system, such as Netcat listening on a port. |
| **Critical Service** | A required application or network service specified in the image README that must remain functional while hardening. |
| **Domain Controller (DC)** | A Windows Server that stores Active Directory and signs in every domain account. It has no local user database. |
| **Group Policy Object (GPO)** | A bundle of Windows settings applied to computers or users. Local, site, domain, and OU GPOs apply in that order, and the last one wins. |
| **Kerberoasting** | Requesting a Kerberos ticket for an account with an SPN and cracking its password offline. Defended with long service account passwords. |
| **Network Level Authentication (NLA)** | A Remote Desktop setting that makes users prove their identity before Windows shows a sign-in screen. |
| **Persistence** | Any mechanism that restarts a program after a reboot or sign-in: a service, scheduled task, Run key, or Startup folder entry. |
| **Principle of Least Privilege** | Granting users and processes only the minimum permissions required to perform their jobs. |
| **README** | The scenario brief on the desktop of every CyberPatriot image defining authorized users, administrators, and critical services. |
| **Scoring Engine** | The background service that periodically checks the VM for resolved vulnerabilities and updates the desktop Scoring Report. |
| **Security Identifier (SID)** | The unique ID Windows uses for every account and group. Permissions and memberships are stored against the SID, not the name. |
| **User Account Control (UAC)** | The Windows feature that runs administrators with a filtered token until they approve an elevation prompt. |
| **User Right** | A system-wide permission such as signing in locally or debugging programs, assigned in `secpol.msc > User Rights Assignment`. |
| **Web Shell** | A script placed in a web server's folder that runs system commands when someone visits it. |
