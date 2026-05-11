def valid_parentheses(s):
    stack=[]
    pairs={")":"(","}":"{","]":"["}
    for char in s:
        if char in "({[":
            stack.append(char)
        else :
            if not stack:
                return False
            top=stack.pop()
            if pairs[char]!=top:
                return False
    return len(stack)==0

if __name__ == "__main__":
    s="(}"
    tests=[
        ("()",True),
        ("()[]{}",True),
        ("(}",False),
        ("(}[}",False),
        ("{[()]}",True),
        (")",False),
        ("(",False),
        ("",True),
    ]
    for s ,expected in tests:
        res=valid_parentheses(s)
        assert res==expected
        print("OK")
