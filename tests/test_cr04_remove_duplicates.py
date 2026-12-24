import importlib.util
import io
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

MODULE_PATH = Path(__file__).resolve().parent.parent / "97281_97337_97519_97650.py"
spec = importlib.util.spec_from_file_location("insurance_system", MODULE_PATH)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class TestCR04RemoveDuplicates(unittest.TestCase):
    def test_duplicates_removed_from_claim_management(self):
        for method in ("display_policy_management", "make_payment", "calculate_payment_duration"):
            self.assertFalse(hasattr(mod.ClaimManagement, method))

    def test_active_methods_kept_in_insurance_system(self):
        for method in ("display_policy_management", "make_payment", "calculate_payment_duration"):
            self.assertTrue(hasattr(mod.InsuranceSystem, method))

    def test_claim_methods_still_exist(self):
        for method in ("file_claim", "view_claims", "update_claim", "delete_claim", "approve_claim", "reject_claim"):
            self.assertTrue(hasattr(mod.ClaimManagement, method))

    def test_main_menu_unchanged_and_exits(self):
        system = mod.InsuranceSystem()
        buf = io.StringIO()
        with patch("builtins.input", return_value="3"), redirect_stdout(buf):
            with self.assertRaises(SystemExit):
                system.display_main_menu()
        output = buf.getvalue()
        self.assertIn("Welcome to the Insurance System", output)
        self.assertIn("1. Login", output)
        self.assertIn("2. Register", output)
        self.assertIn("3. Quit", output)


if __name__ == "__main__":
    unittest.main()