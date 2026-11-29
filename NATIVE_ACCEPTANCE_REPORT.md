# Codex native acceptance

**Local discovery and dispatch PASS_SCOPED. Real-model invocation NOT_RUN.**

The desktop-bundled Codex CLI 0.171.0-alpha.13.2 used a fresh isolated configuration and synthetic project with the complete Skill folder. Native app-server `skills/list` with a fresh scan located the exact enabled entry and returned zero scan errors. The process exited successfully.

A separate explicit `$r03-architecture` invocation used a local loopback fixture response endpoint. It received one request with the named skill block and exact entry body, then returned the fixture text and the CLI exited successfully. The endpoint used no authorization header. No complete reference body was auto-injected in the first request. This checks native dispatch and initial assembly. Expert cue selection, model behavior, provider compatibility, engineering outcomes and production qualification remain untested. No real model was called.
