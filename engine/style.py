import textwrap

def style(text, st=0, fg=39, bg=49):
    return f"\033[{st};{fg};{bg}m{text}\033[m"

def wrap(text):
    return '\n'.join(textwrap.wrap(text, width=80, replace_whitespace=False))

if __name__ == "__main__":
    text = "This is a test"
    print(style(text, st=1, fg=31))