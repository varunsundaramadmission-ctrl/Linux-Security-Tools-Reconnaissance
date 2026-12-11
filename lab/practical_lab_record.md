# Practical Lab Record — Module 02

## Experiment title
Linux system familiarization and controlled security-tool learning

## Aim
To understand basic Linux system information, permissions, users, groups, processes, reconnaissance concepts, and the roles of common security tools in a safe, authorized lab.

## Requirements
- Personal computer.
- Linux system or an approved Linux virtual machine.
- Python 3 for the optional local inventory script.
- Documentation for Nmap, Wireshark, Burp Suite, and OWASP ZAP.
- A local training environment only, if practical web testing is part of the course.

## Part A — Linux familiarization
1. Open a terminal on your own Linux system or authorized virtual machine.
2. Use `pwd` and `ls` to understand the current directory.
3. Use `whoami` and `id` to view your current account identity.
4. Read the help/manual pages for `ps`, `df`, and `free`.
5. Create a practice folder in your home directory and work only with files in that folder.
6. Record what each command showed. Do not copy private system details into a public repository.

### Observation table
| Item | Actual observation |
|---|---|
| Distribution and version | __________________ |
| Current username (do not publish if private) | __________________ |
| Home directory | __________________ |
| Available disk space (general result) | __________________ |
| One running process observed | __________________ |
| Permission example from a test file | __________________ |

## Part B — Reconnaissance concepts
1. Read the difference between passive and active reconnaissance in the notes.
2. Identify which information can be learned from public documentation without interacting with a target.
3. Review DNS record types and write one sentence describing A, AAAA, MX, NS, and TXT.
4. Explain why active reconnaissance requires explicit permission and a defined scope.

### Reflection
Passive reconnaissance: __________________________________________

Why active reconnaissance needs authorization: ______________________

## Part C — Security tool research
For each tool, write its purpose and one safety rule.

| Tool | Purpose | Safety rule |
|---|---|---|
| Nmap | __________________ | __________________ |
| Wireshark | __________________ | __________________ |
| Burp Suite | __________________ | __________________ |
| OWASP ZAP | __________________ | __________________ |

## Part D — Findings
Record only observations from your own authorized lab. Do not invent results.

| ID | Asset in scope | Observation | Possible impact | Recommended action |
|---|---|---|---|---|
| F-01 | __________ | __________ | __________ | __________ |
| F-02 | __________ | __________ | __________ | __________ |

If no issue was identified, state that no security finding was confirmed during the limited exercise. Do not claim the system is completely secure.

## Result
The learner reviewed Linux fundamentals, reconnaissance concepts, and the purposes and safe contexts of common security tools. Complete this result statement after performing the exercise:

“I practiced __________________ and learned __________________.”

## Conclusion
This practical record demonstrates foundational knowledge of Linux and security-tool concepts while emphasizing authorization, scope control, privacy, and responsible documentation.
