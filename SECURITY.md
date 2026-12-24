# Found a hole?

Please don't open a public issue. Use "Report a vulnerability" under the repository's Security tab, or write to support@promptspellsmith.com.

Two places deserve a careful look:

- `recast` runs coding agents. Its setup script makes a separate user for them and gives that user a copy of your Codex sign-in. It's meant for a container.
- `receipts` runs code that agents wrote. The scorers open it in a headless browser that is offline, and CI runs it with a read-only token and no secrets. Playwright starts Chromium without its own sandbox, so if you check a stranger's runs at home, use a container.
