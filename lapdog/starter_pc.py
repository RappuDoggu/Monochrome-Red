"""Install the bedroom starter selection and corrected Squirtle header in the recovered Ice build."""
import argparse
import hashlib
from pathlib import Path
from struct import pack

# The species IDs index the recovered dex, including regional forms.
PAGES = [
    [("STANDARD TRIO", 0), ("BUG CATERPIE", 10), ("DARK HOUNDOUR", 153), ("DRAGON DRATINI", 147)],
    [("ELEC PIKACHU", 25), ("FAIRY CLEFAIRY", 35), ("FIGHT MACHOP", 66), ("FIRE CHARMANDER", 4)],
    [("FLY PIDGEY", 16), ("GHOST GASTLY", 92), ("GRASS BULBASAUR", 1), ("GROUND CUBONE", 104)],
    [("ICE SANDSHREW", 27), ("NORMAL EEVEE", 133), ("POISON NIDORAN M", 32), ("PSY DROWZEE", 96)],
    [("ROCK GEODUDE", 74), ("STEEL MAGNEMITE", 81), ("WATER SQUIRTLE", 7)],
]
# Unassigned event bits 008-00F, in the saved event array of this build.
CHOICE = 0xd7ce
def word(n):
    return pack("<H", n)
def letters(s):
    return bytes(0x7f if c == " " else ord(c)-65+0x80 for c in s)
class Code:
    def __init__(self, origin):
        self.origin, self.data, self.labels, self.refs = origin, bytearray(), {}, []
    def emit(self, s):
        self.data.extend(bytes.fromhex(s))
    def label(self, name):
        self.labels[name] = self.origin + len(self.data)
    def op(self, opcode, target):
        self.emit(opcode)
        if isinstance(target, str):
            self.refs.append((len(self.data),target))
            target = 0
        self.data.extend(word(target))
    def finish(self):
        for n,name in self.refs:
            self.data[n:n+2] = word(self.labels[name])
        return self.data

def install(rom):
    if hashlib.sha1(rom).hexdigest() != "f906fdc54179e26b3fae6dd789c8e0ddf68f834e":
        raise ValueError("Expected the Ice encounter build")
    r=bytearray(rom)
    def replace(pos, old, new):
        assert r[pos:pos+len(old)] == old and len(old)==len(new)
        r[pos:pos+len(old)]=new
    replace(0xf4000+28*6+6,bytes([21,0]),bytes([21,21]))
    home=Code(0x3ed1)
    home.label("pc")
    home.op("cd",0x3aa3)             # original direct-PC power-on text
    home.op("fa",0xd7d1)
    home.emit("cb 57 c0")            # return after Oak has given the starter
    home.emit("f0 b8 f5 3e 3e e0 b8 ea 00 20")
    home.op("cd",0x4000)
    home.emit("f1 e0 b8 ea 00 20 c9")
    home.label("preview")
    home.op("fa",CHOICE)
    home.emit("a7")
    home.op("ca","vanilla")
    home.op("fa",0xcf13)             # ball sprite ID
    home.emit("fe 04")
    home.op("ca","reserved")
    home.op("21","otherball")
    home.op("cd",0x3aa3)
    home.op("c3",0x22c8)             # TextScriptEnd
    home.label("reserved")
    home.op("fa",CHOICE)
    home.op("ea",0xcf91)
    home.op("ea",0xd121)
    home.label("vanilla")
    home.emit("3e 05 e0 8c")
    home.op("c3",0x5231)
    home.label("question")
    home.op("fa",CHOICE)
    home.emit("a7")
    home.op("c2","ask")
    home.op("fa",0xcf13)
    home.op("c3",0x5261)
    home.label("ask")
    home.op("21","questiontext")
    home.op("c3",0x5289)
    home.label("identity")
    # Movement later uses the ball's vanilla identity, while the gift uses wcf91.
    home.op("fa",CHOICE)
    home.emit("a7 3e 01")
    home.op("c2","saveball")
    home.op("fa",0xcf91)
    home.label("saveball")
    home.op("ea",0xd79d)
    home.op("fa",0xcf91)
    home.emit("c9")
    for name,lines in [("otherball",["YOUR STARTER IS","IN THE OTHER BALL"]),("questiontext",["TAKE THIS","POKEMON"])]:
        home.label(name)
        home.emit("00")
        home.data.extend(letters(lines[0])+bytes([0x4f])+letters(lines[1])+bytes([0xe6 if name=="questiontext" else 0xe8,0x57]))
    def hook(pos, old, opcode, label, pad=0):
        replace(pos,bytes.fromhex(old),bytes([opcode])+word(home.labels[label])+bytes(pad))
    hook(0x7b63,"cd a3 3a",0xcd,"pc")
    hook(0x1d22d,"3e 05 e0 8c",0xc3,"preview",1)
    hook(0x1d25e,"fa 13 cf",0xc3,"question")
    hook(0x1d29d,"ea 9d d7",0xcd,"identity")
    h=home.finish()
    replace(home.origin,bytes(len(h)),h)
    menu=Code(0x4000)
    for page,entries in enumerate(PAGES):
        menu.label(f"page{page}")
        menu.op("cd",0x351a)         # restore overworld tile buffer
        menu.op("21",0xc3a0)
        menu.emit("06 0e 0e 12")
        menu.op("cd",0x1847)         # draw border
        menu.op("21",0xc3ca)
        menu.op("11",f"text{page}")
        menu.op("cd",0x187a)         # place multi-line list
        menu.op("21",0xcc24)
        menu.emit("3e 02 22 3d 22 af 22 22")
        menu.emit(f"3e {len(entries)+1:02x} 22 3e 03 22 af 77")
        menu.op("ea",0xcc36)
        menu.op("ea",0xcc37)
        menu.op("cd",0x3918)         # HandleMenuInput, B cancels to ordinary PC
        menu.emit("cb 4f c0")
        menu.op("fa",0xcc26)
        menu.emit(f"fe {len(entries):02x}")
        menu.op("ca",f"page{(page+1)%len(PAGES)}")
        menu.emit("d0 5f 16 00")    # last item opens ordinary PC
        menu.op("21",f"ids{page}")
        menu.emit("19 7e")
        menu.op("ea",CHOICE)
        menu.emit("a7")
        menu.op("21","standardmsg")
        menu.op("ca","confirm")
        menu.op("21","reservedmsg")
        menu.op("c3","confirm")
        menu.emit("c9")
    for page,entries in enumerate(PAGES):
        menu.label(f"ids{page}")
        menu.data.extend(v for _,v in entries)
        menu.label(f"text{page}")
        menu.data.extend(bytes([0x4e]).join(letters(s) for s in [k for k,_ in entries]+["NEXT PAGE","PC ITEMS"])+bytes([0x50]))
    menu.label("confirm")
    menu.op("c3",0x3aa3)
    for key,a,b in [("standardmsg","OAK WILL OFFER","THE NORMAL TRIO"),("reservedmsg","OAK RESERVED ONE","OF THE LAB BALLS")]:
        menu.label(key)
        menu.data.extend(bytes([0])+letters(a)+bytes([0x4f])+letters(b)+bytes([0xe8,0x57]))
    m=menu.finish()
    replace(62*16384,bytes(len(m)),m)
    r[334:336]=((sum(r[:334])+sum(r[336:]))%65536).to_bytes(2,"big")
    return r
if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source",type=Path)
    parser.add_argument("output",type=Path)
    args=parser.parse_args()
    data=install(args.source.read_bytes())
    with args.output.open("xb") as f:
        f.write(data)
