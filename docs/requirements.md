# Initial Requirements — MahaSahayak AI Farmer MVP

## Functional requirements

| ID | Requirement | Priority |
|---|---|---|
| FR-01 | A farmer can start a conversation with the assistant. | Must |
| FR-02 | The user can identify as an individual farmer or farmer-group representative. | Must |
| FR-03 | The assistant retrieves relevant schemes from a curated dataset. | Must |
| FR-04 | The assistant asks questions needed for a scheme-specific eligibility assessment. | Must |
| FR-05 | Eligibility is evaluated using explicit, testable rules rather than unsupported LLM guesses. | Must |
| FR-06 | The assistant explains required documents and cites the source/version. | Must |
| FR-07 | The user can upload a synthetic/sample document for OCR and quality checks. | Must |
| FR-08 | The assistant explains official portal steps without bypassing authentication. | Must |
| FR-09 | The prototype stores mock application tracking records. | Must |
| FR-10 | The system can generate a WhatsApp-ready notification. | Must |
| FR-11 | The assistant supports Marathi, Hindi and English responses. | Should |
| FR-12 | An administrator can update the curated scheme knowledge base. | Should |

## Non-functional requirements

- Security: never store government portal passwords or OTPs.
- Privacy: collect the minimum information needed; use synthetic data during development.
- Accuracy: show official source and last-verified date for scheme rules.
- Usability: use short, plain-language guidance suitable for non-technical users.
- Reliability: handle missing data and service errors without inventing an answer.
- Maintainability: separate API, agent workflows, retrieval, rules, and integrations.
- Performance: target ordinary non-LLM API responses under two seconds in local testing.

## MVP boundaries

The initial version does not log in to government accounts, automate OTP/CAPTCHA, submit applications, or claim live status. Those capabilities require an authorized integration and a separate security and permission review.

## Initial acceptance criteria — scheme retrieval

1. A user can describe an agricultural need in plain language.
2. The service retrieves a relevant scheme from the curated sample dataset.
3. The response explains why the scheme matched.
4. The response does not invent missing eligibility criteria.
5. The response identifies the source and verification date.
