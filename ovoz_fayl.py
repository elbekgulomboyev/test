import edge_tts

async def ovoz(txt,path):
    a=edge_tts.Communicate(txt,"uz-UZ-MadinaNeural")
    await a.save(path)