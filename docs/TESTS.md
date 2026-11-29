# Release checks

From the release root run:

```sh
python3 tools/check_release.py
python3 -m unittest discover -s tests -v
```

The checks validate the exact manifest scope and digests, rights and file classes, textual payload, local links, skill entry, sixteen indexed references, twelve core modules, and diagnostic case schema. The security check uses bounded patterns and rejects unsafe local references and unexpected payload types. These checks cover local content and supported Git evidence. They do not establish title, model behavior or interpretation quality. See the [release review](../reports/RELEASE_AUDIT.md) for findings and [research protocol](RESEARCH_STATUS.md) for unrun controls.
