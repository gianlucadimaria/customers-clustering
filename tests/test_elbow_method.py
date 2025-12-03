from nbresult import ChallengeResultTestCase


class TestElbowMethod(ChallengeResultTestCase):
    """Test Elbow Method implementation"""

    def test_correct_range_tested(self):
        """Check k values from 1 to 9"""
        self.assertEqual(len(self.result.inertias), 9, "Hint: Should test k values from 1 to 9 (9 total)")

    def test_inertias_decreasing(self):
        """Check inertias decrease as k increases"""
        for i in range(len(self.result.inertias) - 1):
            self.assertGreater(self.result.inertias[i], self.result.inertias[i + 1], f"Hint: Inertia should decrease: inertia[{i}] should > inertia[{i+1}]")

    def test_n_init_increased(self):
        """Check final model uses n_init=100"""
        self.assertEqual(self.result.final_n_init, 100, "Hint: Final model should use n_init=100 for better convergence")
