# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:

        res = []

        q = collections.deque()
        q.append(root)

        while q:
            for i in range(len(q)):
                cur = q.popleft()
                if cur:
                    res.append(str(cur.val))
                    q.append(cur.left)
                    q.append(cur.right)
                else:

                    res.append("*")
        ",".join(res)
        print(",".join(res))
        return ",".join(res)
                    

        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        data = data.split(",")
        
        q = collections.deque()
        if data[0] != "*":
            root = TreeNode(int(data[0]))
        else:
            return None
        q.append(root)
        i = 1

        while q:
            for _ in range(len(q)):
                cur = q.popleft()
                if data[i] != "*":
                    cur.left = TreeNode(int(data[i]))
                    q.append(cur.left)
                i+=1
                if data[i] != "*":
                    cur.right = TreeNode(int(data[i]))
                    q.append(cur.right)
                i+=1
        return root
