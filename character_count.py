def count_chars(s):
    s = s.lower()
    d = {}
    for c in s:
        if c != ' ':
            d[c] = d.get(c, 0) + 1
    return d

print(count_chars("Hello World"))
