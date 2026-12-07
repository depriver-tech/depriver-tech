"""Build the graduation carousel with GRADUATION_PHOTOS set to the JPEG folder."""
import os
from pathlib import Path

STUDIO = str(Path(__file__).resolve().parents[1])
OUT = str(Path(__file__).resolve().parent / "export") + "/"
os.makedirs(OUT, exist_ok=True)
source = Path(os.environ["GRADUATION_PHOTOS"]).expanduser()
ART_STYLE = "print"
TOTAL = 5
POST_URL = "depriver.tech/blog/graduation-day-2026"

for module in ("base.py", "kit.py", "editorial.py", "photo-story.py"):
    exec((Path(STUDIO) / module).read_text())

photos = {file.stem: file for file in source.rglob("*.JPG")}
slides = [
    ("Graduation · Mahafali", "My graduation", "day in Mbeya.", "Safari yangu",
     "On 5 December 2026, I celebrated my diploma graduation.", "Mbeya, Tanzania", 641, (.5, .34)),
    ("The journey · Safari", "The road", "from Kitwe.", "Hatua kwa hatua",
     "I grew up in Kitwe Village. Learning to code brought me to Mbeya to study and build software.", "Kitwe Village → Mbeya", 614, (.50, .62)),
    ("The diploma years · Masomo", "What I take", "with me.", "Kuuliza ni kujifunza",
     "When I get stuck, I ask a better question, try again, and share what I learn.", "A lesson worth keeping", 663, (.5, .46)),
    ("The celebration · Sherehe", "Time to", "celebrate.", "Hongera!",
     "A little fun in the gown after all those hours of studying.", "5 December 2026", 655, (.50, .43)),
    ("The next chapter · Hatua inayofuata", "Still", "learning.", "Safari inaendelea",
     "I’m continuing with a bachelor’s in Computer Science at MUST. I’ll keep building useful software and sharing what I learn.", "Mbeya University of Science and Technology", 742, (.50, .46)),
]

for number, (label, first, second, handwritten, body, footer, photo, focus) in enumerate(slides, 1):
    slide = page(number, label)
    photo_story_title(slide, first, second, handwritten, width=565)
    slide.para(M, 545, body, f(MED, 31), 425, 49, NAVY)
    photo_frame(slide, photos[f"A17A{photo:04}"], (542, 372, 466, 625), focus)
    horizon(slide, number)
    if number == 1:
        slide.text(M, 1171, footer, f(MED, 26), SOFT)
        cover_footer(slide, "Swipe for the story")
    else:
        slide.text(M, 1185, footer, f(SEMI, 29), WHITE_T)
        slide.text(M, 1260, "depriver.tech" if number == TOTAL else f"{number:02d} / {TOTAL:02d}",
                   f(MED, 23), SOFT)
        slide.text(W - M, 1260, "@_depriver", f(SEMI, 21), WHITE_T, anchor="rs")
    finish(slide)
    slide.save(number)
