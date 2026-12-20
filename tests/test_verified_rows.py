"""A row of the capability matrix marked "Verified" means it met the real hardware, so it has to say which.

Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>. GPL-3.0-or-later.
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

MATRIX = Path(__file__).resolve().parents[1] / "docs" / "CAPABILITY_MATRIX.md"
HARDWARE = re.compile(r"CM5|real [\w-]* ?(?:board|node|camera|radar|ESP32)|on a (?:real )?phone|real nodes|IP cameras|real ESP32", re.IGNORECASE)


class VerifiedRows(unittest.TestCase):
    def test_every_verified_row_names_the_hardware_it_met(self) -> None:
        rows = [line for line in MATRIX.read_text(encoding="utf-8").splitlines() if "| Verified |" in line]
        self.assertTrue(rows)
        for row in rows:
            with self.subTest(row=row[:90]):
                evidence = row.split("| Verified |", 1)[1] + row.split("|")[1]
                self.assertRegex(evidence, HARDWARE)


if __name__ == "__main__":
    unittest.main()
