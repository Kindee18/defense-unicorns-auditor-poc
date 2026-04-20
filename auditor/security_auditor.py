import os
import json
from datetime import datetime

class DefenseUnicornsAuditor:
    def __init__(self, target_dir="terraform"):
        self.target_dir = target_dir
        self.audit_results = []

    def run_security_audit(self):
        print(f"[START] Initiating Airgap-Native Security Audit on {self.target_dir}...")
        
        # 🔍 Local logic engine (No external API calls required)
        for root, _, files in os.walk(self.target_dir):
            for file in files:
                if file.endswith(".tf"):
                    self._audit_file(os.path.join(root, file))

        report = {
            "timestamp": datetime.now().isoformat(),
            "compliance_standard": "NIST 800-53 / FedRAMP Readiness",
            "findings": self.audit_results,
            "summary": {
                "total_violations": len(self.audit_results),
                "status": "FAIL" if len(self.audit_results) > 0 else "PASS"
            }
        }

        print(f"[ANALYSIS] Audit complete. Found {len(self.audit_results)} violations.")
        return report

    def _audit_file(self, filepath):
        with open(filepath, 'r') as f:
            content = f.read()

        # Rule 1: S3 Buckets must have encryption enabled
        if "aws_s3_bucket" in content and "server_side_encryption_configuration" not in content:
            self.audit_results.append({
                "resource": "aws_s3_bucket",
                "file": filepath,
                "violation": "Missing Server-Side Encryption (SSE)",
                "severity": "CRITICAL"
            })

        # Rule 2: No unrestricted ingress (Port 22/3389)
        if "0.0.0.0/0" in content and ("from_port = 22" in content or "from_port = 3389" in content):
            self.audit_results.append({
                "resource": "aws_security_group",
                "file": filepath,
                "violation": "Unrestricted SSH/RDP Access",
                "severity": "CRITICAL"
            })

if __name__ == "__main__":
    # Simulate a run
    auditor = DefenseUnicornsAuditor()
    report = auditor.run_security_audit()
    print(f"[SUCCESS] NIST Compliance Report Generated: {json.dumps(report, indent=2)}")
