class TreeNode:
    def __init__(self):
        self.isWord = False
        self.children = {}

class WordDictionary:

    def __init__(self):
        self.root = TreeNode()
        

    def addWord(self, word: str) -> None:
        cur = self.root
        for i in range(len(word)):
            if word[i] not in cur.children:
                cur.children[word[i]] = TreeNode()
            cur = cur.children[word[i]]
        cur.isWord = True
        

    def search(self, word: str) -> bool:
        cur = self.root
        q = collections.deque()
        q.append((cur,0))

        while q:
            for i in range(len(q)):
                tmpNode,tmpIndex = q.popleft()
                
                if tmpIndex == len(word):
                    if tmpNode.isWord == True:
                        return True
                    else:
                        continue
                if word[tmpIndex] in tmpNode.children:
                    q.append((tmpNode.children[word[tmpIndex]],tmpIndex+1))
                elif word[tmpIndex] == ".":
                    for child in tmpNode.children:
                        q.append((tmpNode.children[child],tmpIndex+1))
        return False
                    

                

        
