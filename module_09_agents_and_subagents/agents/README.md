# Agent register

Every subagent the lab uses, in one place. Add a row when you add an agent
(via a pull request), and bump the version when you change its file.

Names follow the convention from the Module 9 chapter (*What should we call
our agents?*): the mythology hints at the kind of job (Greek for checking
and quality, Egyptian for writing and knowledge, West African Akan for
stories and literature, Yoruba for building and fixing, Norse for fetching
and reporting). The description in the agent file still says plainly what
it does. The version is the `# version:` line in the header of each agent
file; note it with any report you keep, so you know which instructions
produced it.

| Name | Job | Tools | Read-only? | Version | File |
|------|-----|-------|-----------|---------|------|
| Themis | Audits a project against the ENCORE structure and reports findings | Read, Grep, Glob | Yes | 1.1 | `themis.md` |
| Argus | Reviews research code for bugs that change results, duplication and reproducibility problems, and reports findings | Read, Grep, Glob | Yes | 1.0 | `argus.md` |
