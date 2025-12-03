from nbresult import ChallengeResultTestCase


class TestInterpretation(ChallengeResultTestCase):
    """Test cluster interpretation and analysis"""

    def test_labels_added_to_df(self):
        """Check cluster labels added to original df"""
        self.assertIn('label', self.result.df_columns_final, "Hint: Should add 'label' column to df")

    def test_all_clusters_represented(self):
        """Check all 4 clusters have members"""
        self.assertEqual(len(self.result.cluster_sizes), 4, "Hint: Should have 4 distinct clusters")

        for cluster, size in self.result.cluster_sizes.items():
            self.assertGreater(size, 0, f"Hint: Cluster {cluster} should have at least 1 member")

    def test_centroids_shape(self):
        """Check centroids have correct shape"""
        self.assertEqual(self.result.centroids_shape, (4, 4),  "Hint: Centroids should be 4x4 (4 clusters × 4 features)")
