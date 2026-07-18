class TreeNode:
    def __init__(self,val):
        self.data=val
        self.left=None
        self.right=None

class BinaryTree:
    def inorder(self,root):
        if root is None:
            return
        self.inorder(root.left)
        print(root.data,end=" ")
        self.inorder(root.right)

    def preorder(self,root):
        if root is None:
            return
        print(root.data,end=" ")
        self.preorder(root.left)
        self.preorder(root.right)

    def postorder(self,root):
        if root is None:
            return
        self.postorder(root.left)
        self.postorder(root.right)
        print(root.data,end=" ")

root=TreeNode(5)
root.left=TreeNode(3)
root.right=TreeNode(8)
root.left.left=TreeNode(1)
root.left.right=TreeNode(4)
root.right.right=TreeNode(7)
root.right.right.left=TreeNode(3)

b=BinaryTree()
b.inorder(root)
print()
b.preorder(root)
print()
b.postorder(root)
