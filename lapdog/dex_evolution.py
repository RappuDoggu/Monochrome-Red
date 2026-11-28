"""Add evolution details to the published Caterpie build. Select opens details."""
import argparse
from hashlib import sha1
from pathlib import Path
from starter_pc import Code, word

MAPS = {51:"Viridian Forest",83:"Power Plant",105:"Mt Moon Square",162:"Seafoam B4F",
        165:"Mansion 1F",214:"Mansion 2F",215:"Mansion 3F",216:"Mansion B1F"}
MOVES = {166:"Metal Claw",169:"Iron Tail",184:"Outrage",250:"AncientPower"}

def tiles(s):
    return bytes(127 if c==" " else 246+int(c) if c.isdigit() else ord(c)+63 for c in s)

def build(source):
    assert sha1(source).hexdigest()=="6c2ec1709bbf01a4690be16af5f0b5fca84f343c"
    rom=bytearray(source)
    bank=Code(0x4000)
    home=Code(0x3f90)
    home.emit("f0 b8 f5 3e 3f e0 b8 ea 00 20")
    home.op("cd",0x4000)
    home.emit("f1 e0 b8 ea 00 20 c9")
    def line(addr,label):
        bank.op("21",addr)
        bank.op("11",label)
        bank.op("cd",0x187a)
    def accept():
        bank.op("cd",0x368b)
        bank.emit("f0 b5")
    line(0xc3a0+17*20+3,"hint")
    bank.label("entrywait")
    accept()
    bank.emit("cb 57")  # SELECT
    bank.op("c2","open")
    bank.emit("e6 03")
    bank.op("ca","entrywait")
    bank.emit("c9")
    bank.label("open")
    bank.op("fa",0xcf91)
    bank.emit("3d 5f 16 00")
    bank.op("21","index")
    bank.emit("19 19 2a 66 6f")  # HL points to first page
    bank.label("draw")
    bank.emit("e5")
    bank.op("cd",0x1834)
    bank.emit("e1 2a 5f 56 23 d5 54 5d")  # stack = next page, DE = encoded lines
    bank.op("21",0xc3a0+21)
    bank.op("cd",0x187a)
    bank.label("pagewait")
    accept()
    bank.emit("cb 4f")
    bank.op("c2","close")
    bank.emit("e6 01")
    bank.op("ca","pagewait")
    bank.emit("e1 7c b5 c8")
    bank.op("c3","draw")
    bank.label("close")
    bank.emit("e1 c9")
    bank.label("hint")
    bank.data.extend(tiles("SELECT EVOLUTION")+b'\x50')
    bank.label("index")
    for slot in range(1,209):
        bank.op("",f"page{slot}-0")

    items=source[0x45d6:0x49c0].split(b'\x50')
    def name(slot):
        return source[0x1c224+(slot-1)*10:0x1c224+slot*10].rstrip(b'\x50')
    count=0
    for slot in range(1,209):
        addr=0x39406+(slot-1)*2
        p=0x38000+int.from_bytes(source[addr:addr+2],"little")%16384
        branches=[]
        while source[p] in (1,2,3,4,5):
            kind,arg=source[p:p+2]
            size=4 if kind==2 else 3
            target=source[p+size-1]
            if kind==1: condition=[tiles(f"Reach level {arg}")]
            elif kind==2: condition=[tiles("Use ")+items[arg-1]]
            elif kind==3: condition=[tiles("Trade")]
            elif kind==4: condition=[tiles("Level up in"),tiles(MAPS[arg])]
            else: condition=[tiles("Level up knowing"),tiles(MOVES[arg])]
            branches.append([tiles("Evolves into"),name(target),*condition])
            count+=1
            p+=size
        pages=branches or [[tiles("No evolution")]]
        for n,entry in enumerate(pages):
            bank.label(f"page{slot}-{n}")
            more=n+1<len(pages)
            bank.op("",f"page{slot}-{n+1}" if more else 0)
            lines=[name(slot),tiles("Evolution"),*entry,tiles("A NEXT  B EXIT" if more else "A OR B TO EXIT")]
            assert len(lines)<=8 and max(map(len,lines))<=18
            bank.data.extend(bytes([0x4e,0x4e]).join(lines)+b'\x50')
    assert count==115
    for offset,data in [(63*16384,bank.finish()),(0x3f90,home.finish())]:
        assert not any(rom[offset:offset+len(data)])
        rom[offset:offset+len(data)]=data
    assert len(bank.data)<=16384 and source[0x4042d:0x40436]==bytes.fromhex("cd8b36f0b5e60328f7")
    rom[0x4042d:0x40436]=bytes.fromhex("cd903f")+bytes(6)
    rom[334:336]=((sum(rom[:334])+sum(rom[336:]))%65536).to_bytes(2,"big")
    return rom
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("source",type=Path)
    p.add_argument("output",type=Path)
    a=p.parse_args()
    result=build(a.source.read_bytes())
    with a.output.open("xb") as f:
        f.write(result)
