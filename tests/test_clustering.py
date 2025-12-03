from nbresult import ChallengeResultTestCase


class TestClustering(ChallengeResultTestCase):
    """Test K-Means clustering"""

    def test_simple_kmeans_has_2_clusters(self):
        """Check initial model has 2 clusters"""
        self.assertEqual(self.result.simple_n_clusters, 2, "Hint: Simple K-Means should have 2 clusters")

    def test_simple_kmeans_has_labels(self):
        """Check labels were added to df_orders"""
        self.assertIn('k_means_pred', self.result.df_orders_cols_after_simple, "Hint: Should add 'k_means_pred' column to df_orders")

    def test_inertia_reasonable(self):
        """Check inertia is reasonable"""
        self.assertGreater(self.result.simple_inertia, 0, "Hint: Inertia should be positive")
        self.assertLess(self.result.simple_inertia, 1000000, f"Hint: Inertia seems too high: {self.result.simple_inertia:,.0f}")
