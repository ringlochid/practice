class Solution:
    def simplifyPath(self, path: str) -> str:
        stack = []
        pathlist = path.split('/')
        for content in pathlist:
            if content != "":
                if content == "..":
                    if not stack:
                        continue
                    stack.pop()
                elif content == ".":
                    continue
                else:
                    stack.append(content)
        return "/" + "/".join(stack)
