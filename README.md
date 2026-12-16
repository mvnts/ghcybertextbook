# Maddoc of Wisdom

[![Build Textbook PDF](https://github.com/mvnts/ghcybertextbook/actions/workflows/build-pdf.yml/badge.svg)](https://github.com/mvnts/ghcybertextbook/actions/workflows/build-pdf.yml)

A defensive cybersecurity textbook for AFA CyberPatriot competitors, from a first practice image up to National Finals. It covers Windows and Linux hardening, Cisco networking, forensics, and live defense against a red team. The book is written in [Quarto](https://quarto.org) and builds to a single PDF.

The scope is defensive only. CyberPatriot is a defense competition, so the book teaches hardening, auditing, forensics, and network security, and never offensive techniques.

## Authors

Maddox Sanoy, Gevorg Marutyan, and Aarav Arora.

## Get the PDF

Every push to `main` builds the book with GitHub Actions.

1. Open the [Actions tab](https://github.com/mvnts/ghcybertextbook/actions/workflows/build-pdf.yml) and click the latest successful run.
2. Download the `textbook-pdf` artifact at the bottom of the run page and unzip it.

## Contents

| Part | Chapters | Status |
| :--- | :--- | :--- |
| Preface | Book roadmap and ethical scope | Drafted |
| I. Foundations & Competition Mastery | How CyberPatriot works, core principles, forensics and incident investigation | Drafted |
| II. Windows Desktop & Server | Users and access control, Group Policy and auditing, services and malware, Server hardening | Planned |
| III. Linux Administration & Hardening | Fundamentals, PAM and sudo, services and firewall, critical services, RHEL family, enterprise services and containers, MAC/boot/auditd/PKI, troubleshooting | Drafted |
| IV. Cisco Networking & Packet Tracer | OSI and TCP/IP, subnetting, IOS hardening, routing/ACLs/NAT | Planned |
| V. National Finals & Anti-Red-Team Defense | Forensics mastery and anti-red-team defense are drafted; Finals format and strategy is planned | In progress |
| Appendix A | Legal tools, utilities, and rules-compliant scripting | Drafted |
| Appendix B | Printable round-day checklists | Planned |

[`outline.md`](outline.md) has the chapter-by-chapter plan and the current status of each file.

## Build it yourself

You need [Quarto](https://quarto.org/docs/get-started/) and a LaTeX install. TinyTeX is the easiest one:

```bash
quarto install tinytex
quarto render --to pdf
```

The PDF lands in `_book/`. The book uses the DejaVu Sans font, so install it if the render complains about a missing font.

## Repository layout

```text
_quarto.yml        book settings and chapter order
index.qmd          preface
chapters/          chapter files, grouped by part (linux/, nationals/)
appendices/        appendix files
cover.pdf          cover page, inserted as the first page of the PDF
figures/           diagrams as vector PDFs; figures/src/ has the scripts that draw them
outline.md         full chapter plan and status
style-guide.md     tone, structure, and formatting rules for every chapter
.github/workflows/ PDF build
```

## Contributing

1. Read [`outline.md`](outline.md) so your chapter doesn't overlap an earlier one, then follow [`style-guide.md`](style-guide.md).
2. Run `git pull` before you start. Split work by chapter file so two people aren't editing the same file at once.
3. Create the `.qmd` file first, then add it to `_quarto.yml`. Quarto fails the build if `_quarto.yml` lists a file that doesn't exist.
4. Update the chapter's status in `outline.md` (`[Planned]`, `[Drafted]`, or `[Reviewed]`).
5. Render locally, or push and check that the Actions build passes.

To change a diagram, edit `figures/src/make_figures.py` or the `.dot` file next to it, then run `python3 figures/src/make_figures.py` from the repo root. It needs matplotlib and Graphviz. Insert a figure in a chapter with a relative path and a `fig-` label, for example `![Caption.](../figures/name.pdf){#fig-name width="100%"}`.

## License

The book is licensed under [Creative Commons Attribution 4.0 International](LICENSE) (CC BY 4.0). You can share and adapt it for any purpose, including commercially, as long as you credit the authors and link to the license.

To credit it, use: *Maddoc of Wisdom* by Maddox Sanoy, Gevorg Marutyan, and Aarav Arora, licensed under CC BY 4.0.
