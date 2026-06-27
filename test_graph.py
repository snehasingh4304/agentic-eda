from graphs.eda_graph import create_graph

graph = create_graph()

print("✅ Graph Compiled Successfully!")

result = graph.invoke({})

print("\n========== FINAL GRAPH STATE ==========\n")

print(result.keys())