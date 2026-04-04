import numpy as np
import networkx as nx

# Example: 200 timepoints, 5 brain regions
time_series = np.random.rand(200, 5)

# Correlation matrix
conn = np.corrcoef(time_series.T)

# Threshold
adj = (conn > 0.3).astype(int)
np.fill_diagonal(adj, 0)

# Graph
G = nx.from_numpy_array(adj)

print("Density:", nx.density(G))
print("Degrees:", dict(G.degree()))