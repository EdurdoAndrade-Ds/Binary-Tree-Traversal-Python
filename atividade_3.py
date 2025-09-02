import random
import graphviz
import os

class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

class BinaryTree:
    def __init__(self):
        self.root = None

    def insert(self, value):
        if self.root is None:
            self.root = Node(value)
        else:
            self._insert(self.root, value)

    def _insert(self, node, value):
        if value < node.value:
            if node.left is None:
                node.left = Node(value)
            else:
                self._insert(node.left, value)
        else:
            if node.right is None:
                node.right = Node(value)
            else:
                self._insert(node.right, value)

    def visualize(self, node=None, level=0, prefix="Root: "):
        if node is None:
            node = self.root
        print("    " * level + prefix + str(node.value))
        if node.left:
            self.visualize(node.left, level + 1, "L--- ")
        if node.right:
            self.visualize(node.right, level + 1, "R--- ")

    def inorder(self):
        return self._inorder(self.root)

    def _inorder(self, node):
        if node is None:
            return []
        return self._inorder(node.left) + [node.value] + self._inorder(node.right)

    def preorder(self):
        return self._preorder(self.root)

    def _preorder(self, node):
        if node is None:
            return []
        return [node.value] + self._preorder(node.left) + self._preorder(node.right)

    def postorder(self):
        return self._postorder(self.root)

    def _postorder(self, node):
        if node is None:
            return []
        return self._postorder(node.left) + self._postorder(node.right) + [node.value]

    def export_graphviz(self, filename):
        dot = graphviz.Digraph()
        def add_nodes_edges(node):
            if node:
                dot.node(str(node.value))
                if node.left:
                    dot.edge(str(node.value), str(node.left.value), label="L")
                    add_nodes_edges(node.left)
                if node.right:
                    dot.edge(str(node.value), str(node.right.value), label="R")
                    add_nodes_edges(node.right)
        add_nodes_edges(self.root)
        dot.render(filename, format='png', cleanup=True)
        print(f"Imagem gerada: {filename}.png")

if __name__ == "__main__":
    print("Árvore com valores fixos: [55, 30, 80, 20, 45, 70, 90]")
    fixed_values = [55, 30, 80, 20, 45, 70, 90]
    tree_fixed = BinaryTree()
    for v in fixed_values:
        tree_fixed.insert(v)
    print("Visualização da árvore fixa:")
    tree_fixed.visualize()
    tree_fixed.export_graphviz("arvore_fixa")
    print("Travessia In-Order:", tree_fixed.inorder())
    print("Travessia Pre-Order:", tree_fixed.preorder())
    print("Travessia Post-Order:", tree_fixed.postorder())

    print("\nÁrvore com valores randômicos:")
    random_values = random.sample(range(10, 100), 10)
    print("Valores randômicos:", random_values)
    tree_random = BinaryTree()
    for v in random_values:
        tree_random.insert(v)
    print("Visualização da árvore randômica:")
    tree_random.visualize()
    tree_random.export_graphviz("arvore_randomica")
    print("Travessia In-Order:", tree_random.inorder())
    print("Travessia Pre-Order:", tree_random.preorder())
    print("Travessia Post-Order:", tree_random.postorder())
