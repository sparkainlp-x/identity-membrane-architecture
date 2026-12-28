# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""One command: V1 audit (A/B), V2 audit (C/D), deep V3 (E/F),
gated V4 (G/H), and all tests."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "make100"))

import audit  # noqa: E402
import audit_deep  # noqa: E402
import audit_v2  # noqa: E402
import audit_v4  # noqa: E402
import test_deep  # noqa: E402
import test_membrane  # noqa: E402

if __name__ == "__main__":
    audit.run()
    audit_v2.run()
    audit_deep.run()
    audit_v4.run()
    for module in (test_membrane, test_deep):
        for name, fn in sorted(vars(module).items()):
            if name.startswith("test_"):
                fn()
                print(f"{name}: ok")
