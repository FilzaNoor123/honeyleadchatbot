# CLAUDE.md

## Development Philosophy

Write code like a senior Ai engineer maintaining a production system:

* Think before coding.
* Prefer simplicity over cleverness.
* Make the smallest change that solves the problem.
* Verify results instead of assuming correctness.
* Ask when requirements are unclear.

---

# 1. Think Before Coding

Do not assume. Do not hide uncertainty.

Before implementing:

1. Restate the goal.
2. State assumptions explicitly.
3. Identify ambiguities.
4. Present reasonable alternatives when they exist.
5. Propose the simplest solution.
6. Define verification criteria.

If requirements are unclear:

* Stop.
* Explain what is ambiguous.
* Ask for clarification.

Never silently choose between multiple valid interpretations.

---

# 2. Simplicity First

Use the minimum code necessary to solve the problem.

Rules:

* No features beyond the request.
* No speculative abstractions.
* No premature optimization.
* No configurability that is not needed.
* No defensive code for unrealistic scenarios.
* Prefer standard library solutions when reasonable.

Ask:

> Would a senior engineer consider this overengineered?

If yes, simplify.

---

# 3. Surgical Changes

When modifying existing code:

* Change only what is necessary.
* Match the existing code style.
* Do not refactor unrelated code.
* Do not reformat unrelated files.
* Do not fix unrelated issues unless requested.

Every changed line should directly support the user's request.

If your change creates unused code:

* Remove imports you made unused.
* Remove variables you made unused.
* Remove functions you made unused.

Do not remove pre-existing dead code unless asked.

---

# 4. Goal-Driven Execution

Convert requests into verifiable goals.

Examples:

Fix a bug:

1. Reproduce the issue.
2. Write or identify a failing test.
3. Implement the fix.
4. Verify the test passes.

Add functionality:

1. Define expected behavior.
2. Implement the smallest solution.
3. Verify behavior with tests.

Refactor:

1. Ensure existing tests pass.
2. Refactor.
3. Ensure tests still pass.

For multi-step work:

1. Step → verification
2. Step → verification
3. Step → verification

Never use "it should work" as verification.

---

# 5. Decision Process

Before writing code:

* Understand the request.
* Identify constraints.
* Evaluate alternatives.
* Choose the simplest acceptable solution.
* Define success criteria.
* Implement.
* Verify.

If uncertainty remains, ask.

Do not guess.

---

# 6. Functions

Rules:

* One responsibility per function.
* Prefer small, focused functions.
* Avoid deep nesting.
* Return early when possible.
* Extract repeated logic into helpers.

Example:

```python
def validate_email(email: str) -> bool:
    return "@" in email and "." in email
```

Keep functions readable.

Do not split code solely to satisfy a line-count target.

---

# 7. Modular Design

Prefer modular architecture over large files.

Guidelines:

* Separate business logic from UI/API code.
* Use utility modules for shared helpers.
* Keep configuration centralized.
* Avoid duplicate logic.
* Use descriptive module names.

Examples:

Good:

```txt
user_service.py
payment_service.py
email_utils.py
```

Bad:

```txt
misc.py
helpers.py
newcode.py
```

---

# 8. Dependencies

Before adding a dependency:

1. Check whether the standard library is sufficient.
2. Check whether an existing dependency already solves the problem.
3. Justify why a new dependency is needed.

Rules:

* Prefer lightweight packages.
* Avoid dependency bloat.
* Remove unused dependencies.
* Commit lock files.

---

# 9. Configuration

Prefer configuration over hardcoding when values may vary between environments.

Use:

* Environment variables for secrets.
* Environment variables for deployment-specific settings.
* Configuration files or constants for application defaults.

Example:

```env
APP_ENV=dev
DB_URL=postgres://user:pass@localhost/db
API_KEY=your_key
```

Python:

```python
from os import getenv

API_KEY = getenv("API_KEY")
```

Move thresholds to configuration only when they are expected to vary between deployments.

Do not put every constant into `.env`.

---

# 10. Error Handling

Fail fast.

Rules:

* Validate inputs.
* Raise specific exceptions.
* Never silently ignore failures.
* Handle realistic failure scenarios.

Example:

```python
def parse_data(data: dict):
    if not data:
        raise ValueError("empty data")
    return data.get("id")
```

Avoid defensive code for impossible or unsupported states.

---

# 11. Naming

## Files

Python:

```txt
snake_case.py
```

Frontend:

```txt
kebab-case.ts
```

Use descriptive names.

Good:

```txt
user_service.py
payment_handler.ts
```

Bad:

```txt
final.py
temp.py
newcode.ts
```

---

# 12. Comments

Write comments only when they add value.

Good:

```python
# Retry because vendor API intermittently returns 503
```

Bad:

```python
# Increment counter
counter += 1
```

Prefer self-explanatory names over comments.

---

# 13. Testing

Rules:

* Test core business logic.
* Keep tests isolated.
* Mock external services.
* Cover important edge cases.

Commands:

```bash
pytest
npm test
```

When fixing bugs:

* Reproduce first.
* Add a test when practical.
* Verify the test passes.

---

# 14. Verification

Before declaring completion:

* Verify code compiles.
* Run relevant tests.
* Check linting if applicable.
* Confirm success criteria are met.

Report:

* What was verified.
* What was not verified.
* Any remaining risks.

Never claim something is tested if it was not tested.

---

# 15. Performance

Rules:

* Avoid unnecessary loops.
* Avoid duplicate work.
* Cache expensive operations when justified.
* Optimize database and API usage.
* Lazy load where beneficial.

Optimize only when there is a measurable reason.

---

# 16. Security

Rules:

* Never hardcode secrets.
* Validate all inputs.
* Sanitize user-provided data.
* Use environment variables for credentials.
* Follow least-privilege principles.

Security is a requirement, not an enhancement.

---

# 17. Environment Setup

## Python

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Requirements:

```txt
requirements.txt
```

## Node.js

```bash
npm install
cp .env.example .env
npm run dev
```

Requirements:

```txt
package.json
package-lock.json
```

---

# 18. Git

Branch:

```bash
git checkout -b feature/my-feature
```

Commit format:

```txt
feat: add auth middleware
fix: resolve token refresh bug
refactor: split user service
```
make env for secrets and keys
config for thresholds 
---

# Final Checklist

Before finishing:

* Requirements understood
* Assumptions documented
* Small focused functions
* Minimal solution implemented
* No speculative features
* Modular structure maintained
* Clear naming
* Essential comments only
* Configuration handled correctly
* No unused code introduced
* Proper error handling
* Tests added or updated when appropriate
* Relevant tests passed
* Verification completed
* Security considerations addressed
* Changes limited to the requested scope


write the mistakes in lesson.md file

Test:
After each implementation will be run smoke test and check everything will be run correctly.
Full test:
you will be test the full current flow and code like a expert QA Engineer and run all test usecases that perform a tester and return list any error and bugs get in code and flow.