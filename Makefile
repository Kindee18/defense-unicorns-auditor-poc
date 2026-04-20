.PHONY: audit test help

help:
	@echo "Defense Unicorns Security Auditor PoC: Airgap Compliance"
	@echo ""
	@echo "Usage:"
	@echo "  make audit    Run the offline security compliance audit"
	@echo "  make test     Run unit tests for the auditor logic"

audit:
	@echo "[START] Starting Airgap Security Audit..."
	@python3 auditor/security_auditor.py

test:
	@echo "[SETUP] Running logic verification..."
	@python3 -m unittest tests/test_auditor.py
