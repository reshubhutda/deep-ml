import numpy as np
import math
def k_means_clustering(points: list[tuple[float, ...]], k: int, initial_centroids: list[tuple[float, ...]], max_iterations: int) -> list[tuple[float, ...]]:
	centroids = initial_centroids
	def euclidean(points, centroids):
		clusters = [[] for _ in range(k)]
		for i in points:
			dist = math.inf
			idx = 0
			for index, j in enumerate(initial_centroids):
				x = math.dist(i,j)
				if x<dist:
					dist = x
					idx = index
			clusters[idx].append(i)
		return clusters
	def compute_centroids(clusters):
		new_centroids = []
		for cluster in clusters:
			if len(cluster) == 0:
				new_centroids.append((0.0, 0.0))
			arr = np.array(cluster)
			mean = np.mean(arr, axis=0)
			new_centroids.append(tuple(mean))
		return new_centroids
	
	for _ in range(max_iterations):
		clusters = euclidean(points, centroids)
		centroids = compute_centroids(clusters)


	return centroids