import copy
import unittest
from validate_project_setup import parse, validate

BASE = {
    "schema":"eaiw-project-setup/1", "mode":"multi-ai",
    "source_of_truth":"example/demo, main protected", "owner":"Owner role",
    "roles":{"coordinator":"Agent A","implementer":"Agent A","auditor":"Reviewer B","integrator":"Reviewer C"},
    "communication":{"method":"a2a-mailbox","destination":"Authorized private issue, example only","enabled":False,"verification_reference":None},
    "permissions":{"spend":"none","actions":"explicit-owner-approval","merge":"explicit-owner-approval","publish":"explicit-owner-approval"},
    "validation":{"test_environment":"isolated synthetic fixture","checks":["unit tests"],"gates":["independent audit then owner approval"]},
    "reservation_hours":24,"triggers":[],"confirmation_reference":"Fictional owner approval record"
}

class SetupTests(unittest.TestCase):
    def setUp(self):
        self.x = copy.deepcopy(BASE)
    def test_valid_disabled(self):
        self.assertEqual(validate(self.x), [])
    def test_missing_role(self):
        del self.x["roles"]["integrator"]
        self.assertTrue(validate(self.x))
    def test_duplicate_invalid_roles(self):
        self.x["roles"]["auditor"] = " agent a "
        self.assertTrue(validate(self.x))
    def test_fallback_conflict(self):
        self.x["fallbacks"] = {"integrator":"Agent A"}
        self.assertTrue(validate(self.x))
    def test_single_pending(self):
        self.x["mode"] = "single-ai"
        self.x["roles"].update(auditor=None, integrator=None)
        self.assertEqual(validate(self.x), [])
        self.x["mode"] = "multi-ai"
        self.assertTrue(validate(self.x))
    def test_enabled_missing_verification(self):
        self.x["communication"]["enabled"] = True
        self.assertTrue(validate(self.x))
        self.x["communication"]["verification_reference"] = "Fictional round-trip report"
        self.assertEqual(validate(self.x), [])
    def test_false_placeholder(self):
        self.x["communication"]["destination"] = "[DESTINATION]"
        self.assertTrue(validate(self.x))
    def test_no_paid_permission(self):
        self.x["permissions"]["spend"] = "allow"
        self.assertTrue(validate(self.x))
        self.x["permissions"]["spend"] = "explicit-owner-approval"
        self.assertEqual(validate(self.x), [])
    def test_secret(self):
        self.x["communication"]["destination"] = "https://example.invalid/path?X-Amz-Signature=synthetic"
        self.assertTrue(validate(self.x))
    def test_blank(self):
        self.x["owner"] = "  "
        self.assertTrue(validate(self.x))
    def test_duplicate_json(self):
        with self.assertRaises(ValueError):
            parse('~~~'.replace('~', chr(96))+'json\n{"x":1,"x":2}\n'+chr(96)*3)
    def test_legacy_and_json(self):
        import json
        fence = chr(96)*3
        self.assertEqual(parse(fence+"text\nFuente de verdad: legacy example\n"+fence+"\n"+fence+"json\n"+json.dumps(self.x)+"\n"+fence+"\n"), self.x)
    def test_two_blocks(self):
        fence=chr(96)*3
        with self.assertRaises(ValueError):
            parse((fence+"json\n{}\n"+fence+"\n")*2)

if __name__ == "__main__":
    unittest.main()
