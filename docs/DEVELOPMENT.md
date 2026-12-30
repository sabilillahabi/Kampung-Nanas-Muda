# Development and releases

**Version 0.2.0-draft** is an authored candidate, not an approved production baseline. Keep `main` traceable; make changes on a branch and review a small diff before accepting or distributing it. Use the manifest as the inventory.

1. Open a concrete issue: observed failure with test artifact, location/time, intended behavior, impact, baseline and reproduction method. If no actual evidence, label hypothesis.
2. Select the smallest skill responsible. Add only instructions or tool changes that solve the failure. Keep SKILL.md concise; place task-specific scripts/assets inside the same skill directory; only use relative paths.
3. For a new version update manifest status/version, changelog and relevant compatibility/benchmark results. Do not mutate a generated archive or claim compatibility merely because structural tests pass.
4. Run `python3 tools/validate_library.py`, `python3 -m unittest discover -s tests -v`, and `python3 tools/build_packs.py --output dist`.
5. Independently review changed workflow and execute applicable synthetic and actual artifacts; compare the baseline. Record limitations. Obtain approval before wider installation.
6. Deploy only the approved revision, not arbitrary main. Verify contents and SHA-256 before import. Preserve previous package/version and provide rollback instructions; confirm tool availability in target agent environment.

Only the four exact Founder-authorized OS r5/errata/reviewer artifact paths and hash/size pairs are approved binary exceptions. Do not include actual source production assets, private logs, secrets, credentials or personal metadata. The repository is public. Third-party content must be legally redistributable under applicable terms; the current skill prose, synthetic fixtures and diagnostic tools are authored for KNM, no third-party bundled code or asset. No open-source license is asserted until the repository owner chooses one. No paid service is needed for the local validator and tests. Use a trusted local Python interpreter; inspect scripts before executing in a privileged environment.
