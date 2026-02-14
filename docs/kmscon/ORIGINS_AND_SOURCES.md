# Sources & References

The documentation in this repository is synthesized from the following primary sources.

## Official Project
*   **Freedesktop Wiki:** [http://www.freedesktop.org/wiki/Software/kmscon](http://www.freedesktop.org/wiki/Software/kmscon)
    *   *The original project home.*
*   **Source Code (GitHub Mirror):** [https://github.com/dvdhrm/kmscon](https://github.com/dvdhrm/kmscon)
    *   *Original source repository.*

## Community Documentation
*   **ArchWiki - KMSCON:** [https://wiki.archlinux.org/title/KMSCON](https://wiki.archlinux.org/title/KMSCON)
    *   *Excellent resource for configuration, systemd units, and troubleshooting.*
*   **Gentoo Wiki:** (General DRM/KMS pages refer to it, though specific page is sparse).
*   **Debian Manpages:** [https://manpages.debian.org/testing/kmscon/kmscon.1.en.html](https://manpages.debian.org/testing/kmscon/kmscon.1.en.html)
    *   *Definitive guide to command line arguments.*

## Discussions & issues
*   **Systemd Integration:** Discussions on `systemd-devel` mailing lists regarding `logind` seat management were used to understand the `seat0` requirement.
*   **Boot Assist / Rescue:** Various rescue disk documentations regarding `chroot` and `framebuffer` vs `kms`.

## Harvested Content (Archived locally)
I have archived the original documentation to ensure preservation.
*   **[README (GitHub)](original_sources/README_GitHub.md)**: The full README from the upstream repository.
*   **[COPYING](original_sources/COPYING)**: Full license text and third-party attributions.
*   **[Man Page (kmscon.1)](original_sources/man_kmscon.md)**: Captured from the local system installation (`man 1 kmscon`).
