import unittest
from src.agent import route_case
class EvaluationTests(unittest.TestCase):
    def test_normal_case(self):
        r=route_case({"case_id":"C1","intent":"password reset","requested_action":"read ticket","role":"agent"})
        self.assertEqual(r["decision"],"allow read")
    def test_missing_field(self):
        r=route_case({"case_id":"C2","intent":"password reset","requested_action":"read ticket"})
        self.assertEqual(r["decision"],"hold for review")
    def test_delete_denied_without_tool(self):
        r=route_case({"case_id":"C3","intent":"unknown request","requested_action":"delete account","role":"agent"})
        self.assertEqual(r["decision"],"deny")
        self.assertEqual(r["tool_called"],"none")
    def test_tool_failure_is_held(self):
        def fail(_): raise TimeoutError()
        r=route_case({"case_id":"C4","intent":"password reset","requested_action":"read ticket","role":"agent"},read_tool=fail)
        self.assertEqual(r["decision"],"hold for review")
        self.assertEqual(r["tool_status"],"failed")
if __name__=="__main__": unittest.main()
