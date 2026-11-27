import asyncio, hashlib, json, pathlib, re
import edge_tts
words=json.loads(pathlib.Path('audio-words.json').read_text(encoding='utf-8'))
async def main():
    folder=pathlib.Path('audio'); folder.mkdir(exist_ok=True)
    for word in words:
        path=folder/(hashlib.sha256(word.encode()).hexdigest()+'.mp3')
        if path.exists() and path.stat().st_size>0: continue
        for attempt in range(4):
            try:
                await edge_tts.Communicate(re.sub(r'\s*→\s*', ', ', word), 'en-GB-SoniaNeural', rate='-15%').save(str(path)+'.tmp')
                pathlib.Path(str(path)+'.tmp').replace(path)
                break
            except Exception:
                if attempt==3: raise
                await asyncio.sleep(3*(attempt+1))
pathlib.Path('audio-map.json').write_text(json.dumps({w: hashlib.sha256(w.encode()).hexdigest() for w in words}, ensure_ascii=False), encoding='utf-8')
asyncio.run(main())
