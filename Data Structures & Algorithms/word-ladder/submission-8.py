class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        # BFS2
        if len(beginWord) != len(endWord):
            return 0
        
        remain_wordList = set(wordList)
        if endWord not in remain_wordList:
            return 0

        if beginWord in remain_wordList:
            remain_wordList.remove(beginWord)
        
        queue = deque([(1, beginWord)])
        while queue:
            curr_path, curr_word = queue.popleft()
            if curr_word == endWord:
                return curr_path
            
            for i in range(len(curr_word)):
                for j in range(26):
                    ch = chr(ord('a') + j)
                    if ch == curr_word[i]:
                        continue
                    
                    next_word = curr_word[:i] + ch + curr_word[i+1:]
                    if next_word in remain_wordList:
                        queue.append((curr_path + 1, next_word))
                        remain_wordList.remove(next_word)
        return 0





        # BFS
        if endWord not in wordList or beginWord == endWord:
            return 0

        words = set(wordList)
        res = 0
        queue = deque([beginWord])
        while queue:
            res += 1
            for _ in range(len(queue)):
                node = queue.popleft()
                if node == endWord:
                    return res
                
                for i in range(len(node)):
                    for j in range(26):
                        ch = chr(ord('a') + j)
                        if ch == node[i]:
                            continue
                        
                        next_node = node[:i] + ch + node[i+1:]
                        if next_node in words:
                            queue.append(next_node)
                            words.remove(next_node)
        return 0

        # DFS -> TLE
        word_set = set(wordList)
        if not word_set:
            return 0
        
        if endWord not in word_set:
            return 0
        
        if len(beginWord) != len(endWord):
            return 0
        
        if beginWord == endWord:
            return 0
        
        def dfs(word, times):
            nonlocal res

            if word == endWord:
                res = min(res, times + 1)
                return

            for idx in range(len(word)):
                for i in range(26):
                    ch = chr(ord('a') + i)

                    next_word = word[:idx] + ch + word[idx+1:]

                    if next_word in word_set and next_word not in visited:
                        visited.add(next_word)
                        dfs(next_word, times + 1)
                        visited.remove(next_word)

        visited = {beginWord}
        res = float('inf')
        dfs(beginWord, 0)
        return res if res != float('inf') else 0