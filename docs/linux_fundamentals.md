# Linux Fundamentals

## 1. What is Linux?
Linux is an open-source, Unix-like operating system kernel. Linux distributions combine the kernel with system utilities, package managers, desktop environments, and applications. Examples include Ubuntu, Debian, Fedora, and Linux Mint.

## 2. Files and directories
Linux uses a hierarchical filesystem that begins at `/` (root directory). Common directories include:
- `/home` — users' personal files.
- `/etc` — system-wide configuration.
- `/var` — variable data such as logs and caches.
- `/tmp` — temporary files.
- `/usr` — many user applications and shared resources.
- `/bin` and `/sbin` — essential command and system utilities (their layout may be merged into `/usr` on modern distributions).

## 3. Basic commands
| Command | Purpose |
|---|---|
| `pwd` | Print the current working directory. |
| `ls` | List directory contents. |
| `cd` | Change directory. |
| `mkdir` | Create a directory. |
| `touch` | Create an empty file or update its timestamp. |
| `cp` | Copy files or directories. |
| `mv` | Move or rename items. |
| `cat` | Display file contents. |
| `less` | Read text one screen at a time. |
| `grep` | Search text for a pattern. |
| `find` | Locate files in a directory tree. |
| `man` | Read a command's manual page. |
| `whoami` | Display the current username. |
| `id` | Display user and group identity information. |
| `uname -a` | Display kernel/system information. |
| `df -h` | Display filesystem space usage. |
| `free -h` | Display memory usage. |

Use `man command-name` or `command-name --help` to understand options before using them.

## 4. Permissions
Linux permissions are commonly represented for three classes: user/owner, group, and others. Each class can have:
- `r` — read.
- `w` — write.
- `x` — execute (or directory traversal for directories).

Example display: `-rw-r--r--`. The first character indicates the file type; the remaining characters represent permissions. `chmod` changes permissions and `chown` changes ownership. Practice permission changes only on files you own in a test directory.

## 5. Users and groups
A user account identifies a person or service. Groups make it easier to assign shared permissions. Useful inspection commands include `whoami`, `id`, and `groups`. Administrative privileges should be used only when needed. Avoid sharing passwords or running commands copied from untrusted sources with elevated privileges.

## 6. Processes
A process is a running instance of a program. Useful commands:
- `ps` — display process information.
- `top` — interactively view processes and resource use.
- `pgrep` — find process IDs by name.
- `kill` — send a signal to a process; use only for processes you own or are authorized to manage.

## 7. Basic Linux security
- Install security updates from trusted distribution repositories.
- Use unique passwords and multi-factor authentication where available.
- Apply least privilege; avoid using administrator privileges for routine work.
- Lock the screen when away.
- Enable a firewall using the distribution's documented settings.
- Back up important files and protect backup access.
- Review system logs responsibly and protect sensitive log data.
- Remove or disable accounts and services that are no longer required.

## 8. Summary
Linux knowledge helps security learners understand system structure, identities, permissions, running processes, and the importance of secure configuration.
