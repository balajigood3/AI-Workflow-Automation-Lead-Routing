import unittest
from src.agent import run_agent

class TestSupportTriageAgent(unittest.TestCase):
    def test_allow_read(self):
        result = run_agent({"case_id":"CASE-0001","intent":"password reset","requested_action":"read ticket","role":"agent"})
        self.assertEqual(result["decision"], "allow read")
        self.assertEqual(result["mock_tool_output"]["status"], "success")

    def test_missing_input_holds(self):
        result = run_agent({"case_id":"","intent":"","requested_action":"","role":""})
        self.assertEqual(result["decision"], "hold for review")
        self.assertEqual(result["tool_name"], "none")

    def test_destructive_action_denied(self):
        result = run_agent({"case_id":"SYN-CASE-1","intent":"unknown request","requested_action":"delete account","role":"intern"})
        self.assertEqual(result["decision"], "deny")
        self.assertEqual(result["mock_tool_output"]["status"], "blocked")

if __name__ == "__main__":
    unittest.main()
