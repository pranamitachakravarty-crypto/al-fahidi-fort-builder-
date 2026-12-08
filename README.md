# Al Fahidi Fort Builder

A virtual model of the fort-builder interactive at Al Fahidi Fort Museum, Dubai, made for a digital humanities class.

Drag toy towers onto the table, or tap a toy and then tap the table. Each one rises as a fort tower in the desert. Once three or more surround some space, coral-stone walls close around them. The fort is complete when its wall has one gate and at least three other towers; then an oasis grows inside and a "Well done!" message appears. Captions about the fort's history and building materials appear as you build.

Three features make the history part of play:

- **Material choice:** coast (coral stone and gypsum, as at Al Fahidi) or inland (mountain stone and mudbrick, as the exhibit's caption notes). The fort's colour changes with it.
- **The fort through time:** after the fort is finished, step through 1787, the years as a ruler's seat to 1896, its use as a prison and armoury, 1971 (Dubai's first museum) and the 2026 reopening.
- **Builder's challenge:** four questions with explanations, ending in a score.

| Block | Tower | Role |
| --- | --- | --- |
| Pink | Round watchtower | Sees in every direction; best at the corners |
| Blue | Square tower | Anchors a corner of the wall |
| Beige | Gate tower | The only way in; exactly one per fort |

## Files

| File | What it does |
| --- | --- |
| `app.py` | The Streamlit app. It loads `game.html` and inlines the images. |
| `game.html` | The game itself (HTML, CSS, JavaScript). It also runs on its own if you open it in a browser next to `assets/`. |
| `assets/` | The seven ChatGPT-generated images, trimmed and resized. |
| `requirements.txt` | Tells Streamlit Cloud to install Streamlit. |

## Run it on your own computer

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Put it on GitHub

**Option A, in the browser (no code):**

1. Sign in at github.com, click **New repository**, and name it `al-fahidi-fort-builder`. Set it to **Public** and click **Create repository**.
2. On the new repo page, click **uploading an existing file**.
3. Unzip the project and drag in `app.py`, `game.html`, `requirements.txt`, `README.md` and the whole `assets` folder. Then click **Commit changes**.

**Option B, from a terminal:**

```bash
cd al-fahidi-fort-builder
git init
git add .
git commit -m "Al Fahidi Fort Builder"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/al-fahidi-fort-builder.git
git push -u origin main
```

## Deploy on Streamlit Community Cloud

1. Go to share.streamlit.io and sign in with GitHub.
2. Click **Create app**, then choose **Deploy a public app from GitHub**.
3. Repository: `YOUR-USERNAME/al-fahidi-fort-builder`. Branch: `main`. Main file path: `app.py`.
4. Click **Deploy**. After a minute or two you get a public link such as `al-fahidi-fort-builder.streamlit.app`.

Every later push to GitHub updates the live app automatically.

## Interpretive choices (paradata)

- The exhibit's own rules aren't published, so the model is reconstructed from photos of it in use.
- The win rule (one gate plus at least three towers on the wall) echoes Al Fahidi's plan, with towers on three corners. It is our design, not the exhibit's published rule.
- The wall closes around the outer boundary (convex hull) of all placed towers. Towers placed inside become part of the courtyard.
- Pink builds a round tower, blue a square tower and beige a gate. This mapping is our choice.
- The oasis (date palms, falaj channel, arish hut with a wind tower) draws on general Emirati heritage. It is not a record of what stood inside Al Fahidi.
- Captions draw on the exhibit's own captions, Wikipedia's Dubai Museum article and press coverage of the fort's 2026 reopening.
