"""Add party status navigation, a DV display and direct field Cut to the evolution build."""
from pathlib import Path
from hashlib import sha1
import argparse
from starter_pc import Code

def apply(source):
    if sha1(source).hexdigest()!="3b7d2d04999e1e6acc9bd4c79b85c64d195dfaf3":
        raise ValueError("Expected the evolution-page build")
    rom=bytearray(source)
    def edit(off,old,new):
        assert len(old)==len(new) and rom[off:off+len(old)]==old
        rom[off:off+len(old)]=new
    # Hook the first status page's final wait. Other data sources retain the stock wait.
    home=Code(0x3fa4)
    home.op("fa",0xcc49)
    home.emit("a7")
    home.op("c2","oldwait")
    home.emit("f0 b8 f5 3e 3f e0 b8 ea 00 20")
    home.op("cd",0x7b60)
    home.emit("f1 e0 b8 ea 00 20 7a a7 c8")
    home.emit("f1 f1 e0 d7")  # discard hook return, restore saved tileset for redraw
    home.op("c3",0x56fb)
    home.label("oldwait")
    home.op("c3",0x36bf)
    bank=Code(0x7b60)
    def waitkey():
        bank.op("cd",0x368b)
        bank.emit("f0 b5")
    def put(addr,label):
        bank.op("21",addr)
        bank.op("11",label)
        bank.op("cd",0x187a)
    put(0xc3a0+8*20+1,"hint")
    bank.label("loop")
    waitkey()
    for bit,label in [(2,"dv"),(6,"previous"),(7,"next")]:
        bank.emit(f"cb {0x47+8*bit:02x}")
        bank.op("c2",label)
    bank.emit("e6 03 16 00 c0")
    bank.op("c3","loop")
    bank.label("previous")
    bank.op("fa",0xcf92)
    bank.emit("a7")
    bank.op("ca","loop")
    bank.emit("3d")
    bank.op("c3","change")
    bank.label("next")
    bank.op("fa",0xd168)
    bank.emit("47")
    bank.op("fa",0xcf92)
    bank.emit("3c b8")
    bank.op("d2","loop")
    bank.label("change")
    bank.op("ea",0xcf92)
    bank.emit("16 01 c9")
    bank.label("dv")
    bank.op("cd",0x1834)
    put(0xc3a0+21,"title")
    bank.op("fa",0xcf98)
    bank.op("ea",0xd121)
    bank.op("cd",0x2db9)
    bank.op("21",0xc3a0+61)
    bank.op("cd",0x187a)
    stat_names = ["ATTACK","DEFENSE","SPEED","SPECIAL","HP"]
    for i, name in enumerate(stat_names):
        put(0xc3a0+(5+2*i)*20+1,name)
    for idx in range(4):
        bank.op("fa",0xcfb3+idx//2)
        if idx%2==0:bank.emit("cb 37")
        bank.emit("e6 0f")
        bank.op("21",0xc3a0+(5+2*idx)*20+15)
        bank.op("cd","number")
    # HP DV combines the four low bits, ordered Attack through Special.
    bank.emit("0e 00")
    for idx in range(4):
        bank.op("fa",0xcfb3+idx//2)
        if idx%2==0:bank.emit("cb 37")
        bank.emit("0f cb 11")
    bank.emit("79")
    bank.op("21",0xc3a0+13*20+15)
    bank.op("cd","number")
    bank.label("dvwait")
    waitkey()
    bank.emit("e6 07")
    bank.op("ca","dvwait")
    bank.emit("16 01 c9")
    bank.label("number")
    bank.emit("fe 0a 38 04 36 f7 d6 0a 23 c6 f6 77 c9")
    def string(label,s):
        bank.label(label)
        bank.data.extend(bytes(127 if c==" " else 0x4e if c=="\n" else ord(c)+63 for c in s)+b'\x50')
    string("hint","SELECT DV")
    string("title","INDIVIDUAL DVS")
    for name in stat_names:
        string(name,name)
    # Decode the evolution page layout independently of the engine's variable
    # text line spacing (which changes between a test harness and field menus).
    bank.label("dexlines")
    bank.emit("e5")  # retain the start address of this line
    bank.label("tile")
    bank.emit("1a 13 fe 50")
    bank.op("ca","endtext")
    bank.emit("fe 4e")
    bank.op("ca","newline")
    bank.emit("22")
    bank.op("c3","tile")
    bank.label("newline")
    bank.emit("13 e1 01 28 00 09 e5")
    bank.op("c3","tile")
    bank.label("endtext")
    bank.emit("e1 c9")
    edit(0xfc037,bytes.fromhex("cd 7a 18"),bytes([0xcd])+bank.labels["dexlines"].to_bytes(2,"little"))
    # The bedroom menu needs the same sprite update as the original PC menu.
    helper=bytes.fromhex("e5 d5 cd ae 22 d1 e1 c3 7a 18")
    edit(62*16384+0x1000,bytes(len(helper)),helper)
    signature=bytes.fromhex("cd 7a 18 21 24 cc")
    bank62=source[62*16384:63*16384]
    assert bank62.count(signature)==5
    start=0
    for page in range(5):
        pos=bank62.index(signature,start)
        edit(62*16384+pos,signature[:3],bytes.fromhex("cd 00 50"))
        start=pos+len(signature)
    for offset,data in [(home.origin,home.finish()),(63*16384+bank.origin-0x4000,bank.finish())]:
        edit(offset,bytes(len(data)),data)
    edit(0x1185f,bytes.fromhex("cdbf36"),bytes.fromhex("cda43f"))
    # TryCut already checks the facing tile, a party member with Cut, and Cascade Badge.
    # Keep the overworld text-mode setup/teardown around the original animation.
    edit(0xe0076,bytes.fromhex("21 b9 41 cd a3 3a cd f2 36"),bytes(9))
    edit(0xe008d,bytes.fromhex("21 d1 41 cd a3 3a cd 1c 34 fa 26 cc a7 20 10"),bytes(15))
    # The recovered item names include Jaw/Sail Fossil. Super/Max Repel are
    # IDs 58 and 59; their item-use dispatch slots still pointed elsewhere.
    for item,expected,target,steps in [(58,0x6135,0x612b,200),(59,0x6555,0x6130,250)]:
        assert source[0x8000+target:0x8000+target+5]==bytes([6,steps,0xc3,0x45,0x60])
        edit(0xd576+2*(item-1),expected.to_bytes(2,"little"),target.to_bytes(2,"little"))
    rom[334:336]=((sum(rom[:334])+sum(rom[336:]))%65536).to_bytes(2,"big")
    return rom
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("source",type=Path)
    p.add_argument("output",type=Path)
    a=p.parse_args()
    data=apply(a.source.read_bytes())
    with a.output.open("xb") as f:f.write(data)
