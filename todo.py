import sys, json, pathlib
DB = pathlib.Path("todos.json")
def load(): return json.loads(DB.read_text()) if DB.exists() else []
def save(data): DB.write_text(json.dumps(data, indent=2))
def add(text):
    data = load(); data.append({"text":text,"done":False}); save(data)
def done(i):
    data = load()
    try: data[int(i)-1]["done"] = True; save(data)
    except: print("No such item")
def list_():
    for i,t in enumerate(load(),1):
        mark = "x" if t["done"] else " "
        print(f"[{mark}] {i}. {t['text']}")
if __name__=="__main__":
    if len(sys.argv)<2: print("Usage: add|done|list"); raise SystemExit
    cmd,*args = sys.argv[1:]
    {"add":lambda: add(" ".join(args)),
     "done":lambda: done(args[0]),
     "list":list_}.get(cmd, lambda: print("Usage: add|done|list"))()
