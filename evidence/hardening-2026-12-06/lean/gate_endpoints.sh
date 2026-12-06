#!/bin/bash
# Compile ONLY the final audit file of the (6,9) chain against the compiled modules of the
# 30-file chain (directory 04/dec05/ of this repository, built in dependency order).
# Set LEAN_PATH to the directory holding the resulting .olean files, then run from the repository root.
# On the author's machine this ran through a resource gate; here plain Lean is used.
: "${LEAN_PATH:?set LEAN_PATH to the directory of the compiled chain}"
lake env lean evidence/hardening-2026-12-06/lean/CubicEndpoints_final_audit_file.lean
