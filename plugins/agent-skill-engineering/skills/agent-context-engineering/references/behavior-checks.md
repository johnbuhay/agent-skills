# Behavioral verification

Choose the checks that cover the change. Start with the observable failure or desired behavior and record the runtime, version, launch directory, scope, and entry point so results are reproducible.

| Change | Example fixture | Evidence |
|---|---|---|
| Skill description | Ask to review a plugin manifest, then ask to update an ordinary package manifest | The intended skill selects for the first request. The unrelated request proceeds without loading it. |
| Project instructions | Launch at the repository root and inside a subtree with a narrower rule | The effective guidance at each location matches the intended scope. |
| Agent boundary | Delegate a review against a scratch repo containing a known issue | The agent reports the issue with evidence, respects its tool and write limits, and returns a usable handoff. |
| Hook or connector | Use local fixtures for valid, missing, and malformed inputs | The expected event fires, missing dependencies surface clearly, failure behavior matches the runtime contract, and side effects stay within the fixture. |
| Plugin migration | Install or load the packaged artifact in a clean environment | The intended name resolves, packaged resources open, and existing callers or documented replacements work without relying on the author checkout. |
| Duplicate removal | Compare definitions and resources, then load the surviving installation | The expected entry point resolves with the same behavior and every required reference is available. |

Use representative user wording and expected outcomes that can be checked. For changes in model behavior, compare baseline and candidate under the same runtime and inputs. Repeat cases if results vary. A schema check establishes structure. Discovery proves visibility. Execution demonstrates behavior only for the cases exercised.

If permissions, credentials, installation, or a client version prevent verification, report which behavior remains unverified and the command or scenario that would check it. Keep tests local where practical and use fixture credentials for simulated services.
