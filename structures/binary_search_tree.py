"""
Binary search tree (BST).

Every node has up to two children. Everything in a node's LEFT subtree is
smaller than the node; everything in its RIGHT subtree is bigger. That rule
lets you skip half the remaining tree at every step, like binary search.

Rules:
    - Ignore duplicate inserts (the tree acts like a set).
    - Height of an empty tree is 0; a single node has height 1.

Target complexity (h = height of the tree):
    insert, contains, min, max, remove   O(h)
    inorder, height                      O(n)

    In a balanced tree h is about log2(n). But insert 1, 2, 3, 4, 5 in order
    and you get a straight line with h = n. One of the tests shows this on
    purpose. Self-balancing trees (AVL, red-black) exist to prevent it.

The hard one is remove. Three cases:
    1. The node is a leaf: just unlink it.
    2. It has one child: link its parent straight to that child.
    3. It has two children: replace its value with the smallest value in its
       right subtree (its "successor"), then remove that successor node.
Draw each case on paper before coding it.

Docs drill:
    Recursion is natural for trees. Run:
        import sys; help(sys.getrecursionlimit)
    What is the limit on your machine? What would happen if you inserted
    10,000 sorted numbers and your insert was recursive?
"""


class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        raise NotImplementedError

    def __len__(self):
        raise NotImplementedError

    def insert(self, value):
        raise NotImplementedError

    def __contains__(self, value):
        raise NotImplementedError

    def min(self):
        """Smallest value. Raise ValueError if the tree is empty."""
        raise NotImplementedError

    def max(self):
        """Largest value. Raise ValueError if the tree is empty."""
        raise NotImplementedError

    def inorder(self):
        """Return all values as a list: left subtree, node, right subtree (sorted!)."""
        raise NotImplementedError

    def height(self):
        raise NotImplementedError

    def remove(self, value):
        """Remove value. Raise KeyError if it is not in the tree."""
        raise NotImplementedError
