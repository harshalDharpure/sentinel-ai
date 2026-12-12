# SentinelAI

An AI security and governance workbench. This local prototype demonstrates predefined prompt checks, synthetic email redaction, and a small role-to-tool authorization policy.

> **Status: live research prototype.** Try the [SentinelAI demo](https://sentinel-ai-chi-five.vercel.app/). Pattern matching is incomplete and can miss attacks or legitimate variations. A result with no matching rule is not a safety guarantee.

## First milestone

Run `python app.py` with Python 3.10 or newer, then open http://127.0.0.1:8003. Run `python -m unittest -v` to check the policy and local API. No external dependencies are required. The service binds only to localhost and must not be exposed publicly.

The separate `api/case.py` Vercel function runs only predefined synthetic cases. On 13 December 2026, the public page, instruction-override case, authorization example, and synthetic email redaction were checked. It does not implement a complete public abuse-control system.

## Progress and evidence

The demo runs only three predefined cases; it does not contact arbitrary targets. Authorization is an in-memory example, not real authentication or access enforcement. Email matching is incomplete and is not a PII protection guarantee. There is no persistent audit trail, model integration, evaluation of attack success rates, threat model, or production security review. No benchmark is claimed.

<!-- ecosystem-links:start -->
## Explore the ecosystem

[Live portfolio](https://enterprise-ai-portfolio.vercel.app/) · [GitHub profile](https://github.com/harshalDharpure)

The portfolio is live. Individual project repositories may be prototypes or plans; consult each README for its actual status.

### Projects

- [BankOS AI](https://github.com/harshalDharpure/bankos-ai)
- [CreditMind](https://github.com/harshalDharpure/creditmind)
- [FraudGraph](https://github.com/harshalDharpure/fraudgraph)
- [DocuTrust](https://github.com/harshalDharpure/docutrust)
- [OmniBank](https://github.com/harshalDharpure/omnibank)
- [CoreBank Nexus](https://github.com/harshalDharpure/corebank-nexus)
- [InferOS](https://github.com/harshalDharpure/inferos)
- [ModelForge](https://github.com/harshalDharpure/modelforge)
- [EvalOps](https://github.com/harshalDharpure/evalops)
- [SentinelAI](https://github.com/harshalDharpure/sentinel-ai)
- [SecureShip AI](https://github.com/harshalDharpure/secureship-ai)
- [QualityGrid](https://github.com/harshalDharpure/qualitygrid)
- [HealthGuard AI](https://github.com/harshalDharpure/healthguard-ai)
- [FactoryBrain](https://github.com/harshalDharpure/factorybrain)
- [EnterpriseMind](https://github.com/harshalDharpure/enterprisemind)

### Shared repositories

- [Portfolio site source](https://github.com/harshalDharpure/enterprise-ai-portfolio)
- [Shared infrastructure](https://github.com/harshalDharpure/enterprise-ai-infrastructure)
- [Shared SDK](https://github.com/harshalDharpure/enterprise-ai-shared-sdk)
- [GitOps](https://github.com/harshalDharpure/enterprise-ai-gitops)
- [Documentation](https://github.com/harshalDharpure/enterprise-ai-docs)

<!-- ecosystem-links:end -->
