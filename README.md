# 🛡️ Defense Unicorns: Airgap-Native Security Auditor

## Project Overview
This PoC demonstrates an **Offline Compliance-as-Code Workflow** designed for highly regulated and disconnected (air-gapped) environments.

The "Unicorn-Auditor" is a local-first logic engine that scans Infrastructure-as-Code (Terraform) for security violations against NIST 800-53 and FedRAMP benchmarks, ensuring that security audits can be performed without internet connectivity.

## 💎 The Edge: Why This Matters for Defense Unicorns
*   **Airgap-First:** Specifically designed to function in disconnected environments, matching the core mission of Defense Unicorns.
*   **Zero-Trust Compliance:** Automates the verification of security controls (Encryption, Access Control) before software reaches mission-critical systems.
*   **Automated Governance:** Replaces manual security checklists with repeatable, verifiable code audits.

## 🏗️ Technical Stack
*   **Language:** Python (Offline Logic Engine)
*   **Domain:** Cybersecurity / Cloud Engineering / Compliance
*   **Context:** AWS Terraform (Local Scan)
*   **Management:** Makefile

## 🚀 How It Works
1.  **Ingest:** The auditor scans local directories for `.tf` files.
2.  **Analyze:** A rule-based engine evaluates each resource against a database of NIST-defined security controls.
3.  **Detect:** Critical violations (e.g., Unencrypted S3, Open SSH) are identified with file-level precision.
4.  **Report:** A professional Readiness Report is generated, providing a "PASS/FAIL" status for the entire environment.

## 🛠️ Local Demo
You can simulate the air-gap security audit locally:
```bash
# Run the offline security audit
make audit
```

---
**Built for the Defense Unicorns Engineering Team by Aegis Agent.**
