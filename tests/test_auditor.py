import unittest
from unittest.mock import patch, mock_open
import os
import sys

# Add the auditor directory to sys.path
sys.path.append(os.path.join(os.path.dirname(__file__), '../auditor'))
import security_auditor

class TestDefenseUnicornsAuditor(unittest.TestCase):
    def setUp(self):
        self.auditor = security_auditor.DefenseUnicornsAuditor()

    def test_s3_encryption_violation(self):
        mock_content = "resource \"aws_s3_bucket\" \"insecure\" { bucket = \"test\" }"
        with patch("builtins.open", mock_open(read_data=mock_content)):
            self.auditor._audit_file("test.tf")
            self.assertEqual(len(self.auditor.audit_results), 1)
            self.assertEqual(self.auditor.audit_results[0]["violation"], "Missing Server-Side Encryption (SSE)")

    def test_unrestricted_ssh_violation(self):
        mock_content = "from_port = 22 \n to_port = 22 \n cidr_blocks = [\"0.0.0.0/0\"]"
        with patch("builtins.open", mock_open(read_data=mock_content)):
            self.auditor._audit_file("test.tf")
            # Should find 1 violation
            self.assertTrue(any("Unrestricted SSH/RDP Access" in r["violation"] for r in self.auditor.audit_results))

    def test_compliant_file(self):
        mock_content = "resource \"aws_s3_bucket\" \"secure\" { server_side_encryption_configuration { ... } }"
        with patch("builtins.open", mock_open(read_data=mock_content)):
            self.auditor.audit_results = []
            self.auditor._audit_file("test.tf")
            # Should find 0 violations
            self.assertEqual(len(self.auditor.audit_results), 0)

if __name__ == '__main__':
    unittest.main()
