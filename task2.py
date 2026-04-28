from collections import deque

def is_palindrome(text: str) -> bool:
    # Preprocess the text
    cleaned = ''.join(text.lower().split())
    d = deque(cleaned)
    while len(d) > 1:
        if d.popleft() != d.pop():
            return False
    
    return True

# test: 
print(is_palindrome("level"))          # True
print(is_palindrome("Lorem ipsum dolor sit amet, consectetur adipiscing elit. Curabitur at sapien malesuada, consequat lectus eu, cursus magna. Donec id pellentesque urna. Maecenas eget eros eu sem lacinia dictum. Ut maximus, ligula ac volutpat fringilla, nibh nunc tincidunt enim, at faucibus ante dolor vel nisi. Morbi nec eros in ligula lacinia viverra quis mollis ex. Proin venenatis augue id enim faucibus, eget porta libero bibendum. Cras elementum velit ac purus iaculis eleifend. Donec et erat tortor. Sed porta elit tortor, eu fringilla lectus vulputate egestas. Sed bibendum, turpis non tristique imperdiet, neque est iaculis diam, non sollicitudin justo ex ac erat. Etiam nec nunc id lorem faucibus maximus. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia curae; Duis molestie faucibus tristique."))  # False
print(is_palindrome("hello"))          # False

