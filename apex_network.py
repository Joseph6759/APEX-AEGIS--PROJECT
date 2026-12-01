import sqlite3
import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt

def generate_network():
    print("--- [5/6] GENERATING NETWORK LINK ANALYSIS ---")
    conn = sqlite3.connect("apex_investigation.db")
    
    query = """
        SELECT Sender, Receiver, Amount 
        FROM Transactions 
        WHERE Receiver = 'Apex Global Imports' OR Sender = 'Apex Global Imports'
        ORDER BY Amount DESC LIMIT 20
    """
    df = pd.read_sql_query(query, conn)
    conn.close()

    G = nx.DiGraph()
    for index, row in df.iterrows():
        G.add_edge(row['Sender'], row['Receiver'], weight=row['Amount'])

    plt.figure(figsize=(12, 8))
    pos = nx.spring_layout(G, seed=42)
    
   
    nx.draw_networkx_nodes(G, pos, node_size=2000, node_color='lightgreen', edgecolors='black')
    nx.draw_networkx_edges(G, pos, width=2, arrowsize=20, edge_color='gray')
    nx.draw_networkx_labels(G, pos, font_size=9, font_weight='bold')
    
    edge_labels = nx.get_edge_attributes(G, 'weight')
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=7, font_color='red')
    
    plt.title("Apex Global Imports: Money Flow Network", fontsize=16, fontweight="bold", color="darkred")
    plt.axis('off')
    plt.savefig("apex_network_graph.png", dpi=300, bbox_inches='tight')
    print("Success! Graph saved as 'apex_network_graph.png'")
    plt.show()

if __name__ == "__main__":
    generate_network