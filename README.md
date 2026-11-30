# Táblázatformátumok összehasonlítása nagy nyelvi modelleknél

## 1. A projekt célja

A projekt célja különböző táblázatformátumok (PDF, HTML, Markdown és JSON) összehasonlítása nagy nyelvi modellek segítségével, RAG-alapú megközelítéssel.

A rendszer a PDF-dokumentumokat a Docling segítségével dolgozza fel, majd az előállított dokumentumokat ChromaDB vektoralapú adatbázisban tárolja. A kérdések megválaszolásához az EmbeddingGemma beágyazási modell, valamint a Qwen3:8B és a Llama 3.1 8B nyelvi modellek használhatók.

## 2. Szükséges környezet

A program futtatásához az alábbiak szükségesek:

- Windows 11
- Python 3.13
- Git
- Ollama alkalmazás
- A projekt Python-függőségei
- Az alábbi Ollama-modellek:
  - `embeddinggemma`
  - `qwen3:8b`
  - `llama3.1:8b`

A modellek futtatásához megfelelő memóriával és számítási kapacitással rendelkező számítógép ajánlott.

## 3. A projekt letöltése

A repository letöltése terminálból:

```powershell
git clone https://github.com/adresz/TigerAdrian_Szakdolgozat.git
```

Ezután lépjünk be a projekt könyvtárába:

```powershell
cd TigerAdrian_Szakdolgozat
```

## 4. Python-környezet előkészítése

A projekt könyvtárában hozzunk létre egy virtuális környezetet:

```powershell
python -m venv .venv
```

Aktiváljuk a virtuális környezetet:

```powershell
.\.venv\Scripts\Activate.ps1
```

A sikeres aktiválást a terminál elején megjelenő `(.venv)` jelzi.

A szükséges Python-függőségek telepítése:

```powershell
pip install -r requirements.txt
```

Amennyiben a PowerShell nem engedélyezi a virtuális környezet aktiválását, az aktuális terminálban az alábbi parancs használható:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Ezután ismételjük meg az aktiválási parancsot.

## 5. Ollama és a modellek előkészítése

Telepítsük az Ollama alkalmazást a hivatalos weboldalról:

https://ollama.com/

A szükséges modellek letöltése terminálból:

```powershell
ollama pull embeddinggemma
ollama pull qwen3:8b
ollama pull llama3.1:8b
```

A modellek telepítését követően ellenőrizzük, hogy elérhetők-e:

```powershell
ollama list
```

Az Ollama szolgáltatásnak a program futtatása közben elérhetőnek kell lennie.

## 6. Bemeneti dokumentumok előkészítése

A feldolgozandó PDF-fájlokat az `input_documents` mappába kell helyezni.

A dokumentumok elnevezésénél célszerű egyértelmű, azonosítható fájlneveket alkalmazni.

A program az eredeti PDF-dokumentumokat megőrzi, és a Docling segítségével HTML, Markdown és JSON formátumokra alakítja át őket.

Az átalakított és másolt dokumentumok a `converted_documents` mappába kerülnek.

## 7. A program futtatása

A projekt főkönyvtárából, aktív virtuális környezet mellett indítsuk el:

```powershell
python main.py
```

A program végrehajtja a feldolgozási és tesztelési folyamatot:

1. A bemeneti PDF-dokumentumok feldolgozása.
2. A dokumentumok átalakítása HTML, Markdown és JSON formátumokra.
3. A ChromaDB adatbázis inicializálása.
4. A dokumentumok beágyazása az EmbeddingGemma modell segítségével.
5. A beágyazások mentése a megfelelő adatbázis-gyűjteményekbe.
6. A tesztkérdések lefuttatása a kiválasztott formátumokkal és nyelvi modellekkel.
7. Az eredmények mentése CSV-fájlba.

### Nyelvi modellek kiválasztása

A futtatandó modelleket a `main.py` fájlban lehet kiválasztani.

Alapértelmezésben a jelenlegi program a Llama 3.1 8B modellt használja:

```python
models = [
    # llm_models["qwen"],
    llm_models["llama"],
]
```

Mindkét modell futtatásához a listát az alábbi módon kell módosítani:

```python
models = [
    llm_models["qwen"],
    llm_models["llama"],
]
```

## 8. Az eredmények

A tesztelés eredményei CSV-formátumban kerülnek mentésre a `results` mappába.

A fájl neve az indítás időpontját is tartalmazza, például:

```text
results/
└── results_YYYYMMDD_HHMMSS.csv
```

A fájl többek között az alábbi adatokat tartalmazza:

- A használt nyelvi modell.
- A vizsgált dokumentum azonosítója.
- A kérdés nyelve.
- A vizsgált táblázatformátum.
- A tesztkérdés.
- Az elvárt válasz.
- A generált válasz.
- A visszakeresett dokumentum azonosítója.
- A visszakeresés sikeressége.
- A válasz helyességének értékelésére szolgáló mező.

Az eredményfájl Microsoft Excellel vagy más táblázatkezelő programmal is megnyitható.

## 9. Az adatbázis kezelése

A ChromaDB adatbázis a `chroma_db` mappában található.

A program a korábban létrehozott adatbázis-gyűjteményeket újra felhasználhatja. Amennyiben teljesen új tesztfuttatásra van szükség, a program leállítása után az adatbázis tartalma törölhető.

A következő indításkor a program újra létrehozza a szükséges adatbázis-gyűjteményeket, és elvégzi a dokumentumok beágyazását.

**Figyelem:** Az adatbázis törlésekor a korábban eltárolt vektorok és rekordok elvesznek.

## 10. Fontos megjegyzések

- A szükséges Ollama-modelleket a tesztelés megkezdése előtt le kell tölteni.
- A bemeneti PDF-dokumentumokat az `input_documents` mappában kell elhelyezni.
- A program futtatásakor az Ollama szolgáltatásnak elérhetőnek kell lennie.
- A generált válaszok nem minden esetben helyesek, ezért azokat az elvárt válaszokkal összehasonlítva kell értékelni.
- A projekt elsősorban a szakdolgozatban bemutatott kísérleti környezet reprodukálására szolgál.
