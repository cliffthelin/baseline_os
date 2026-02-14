#!/bin/bash

# Baseline OS Comprehensive Test Suite Runner
# Aggregates library and UI tests into a single vault-persistent report.

VAULT_REPORT_DIR="$HOME/.baseline_os_vault/data/test_reports"
mkdir -p "$VAULT_REPORT_DIR"

TIMESTAMP=$(date +"%Y%m%d_%H%M%S")
REPORT_FILE="$VAULT_REPORT_DIR/master_test_report_$TIMESTAMP.log"

echo "🚀 Starting Baseline OS Comprehensive Test Suite (100+ Tests)" | tee "$REPORT_FILE"
echo "Date: $(date)" | tee -a "$REPORT_FILE"
echo "--------------------------------------------------------" | tee -a "$REPORT_FILE"

# 1. Library Unit Tests
echo -e "\n[1/2] Running Library Unit Tests (unittest)..." | tee -a "$REPORT_FILE"
# Run with python3 directly to capture output
./.venv/bin/python3 tests/test_library_all.py 2>&1 | tee -a "$REPORT_FILE"
LIB_EXIT=${PIPESTATUS[0]}

# 2. UI Integration Tests
echo -e "\n[2/2] Running UI Integration Tests (pytest)..." | tee -a "$REPORT_FILE"
# Run with pytest to handle async markers
./.venv/bin/pytest tests/test_ui_all.py -v 2>&1 | tee -a "$REPORT_FILE"
UI_EXIT=${PIPESTATUS[0]}

echo "--------------------------------------------------------" | tee -a "$REPORT_FILE"
echo -e "\n📊 Final Summary:" | tee -a "$REPORT_FILE"

if [ $LIB_EXIT -eq 0 ] && [ $UI_EXIT -eq 0 ]; then
    echo "✅ ALL TESTS PASSED SUCCESSFULLY" | tee -a "$REPORT_FILE"
    FINAL_EXIT=0
else
    echo "❌ SOME TESTS FAILED" | tee -a "$REPORT_FILE"
    echo "  Library Exit: $LIB_EXIT" | tee -a "$REPORT_FILE"
    echo "  UI Exit Status: $UI_EXIT" | tee -a "$REPORT_FILE"
    FINAL_EXIT=1
fi

echo -e "\n📄 Detailed report saved to: $REPORT_FILE"
exit $FINAL_EXIT
