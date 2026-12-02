class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        parent = list(range(n))

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def unite(a: int, b: int) -> None:
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[ra] = rb

        for a, b in pairs:
            unite(a, b)

        groups: dict[int, list[int]] = defaultdict(list)
        for i in range(n):
            groups[find(i)].append(i)

        res = list(s)
        for idxs in groups.values():
            char_count = [0] * 26
            for idx in idxs:
                char_count[ord(s[idx]) - 97] += 1
            idxs.sort()
            char_idx = 0
            for c in range(26):
                ch = chr(97 + c)
                while char_count[c] > 0:
                    res[idxs[char_idx]] = ch
                    char_idx += 1
                    char_count[c] -= 1
        return "".join(res)