"""Photo layouts for the site's editorial carousel. Load after editorial.py."""


def photo_frame(slide, path, box, focus=(0.5, 0.5), radius=20):
    x, y, width, height = box
    card(slide, (x, y, x + width, y + height), r=radius)
    inset = 5
    dimensions = (k(width - 2 * inset), k(height - 2 * inset))
    with Image.open(path) as original:
        image = ImageOps.exif_transpose(original).convert("RGB")
        image = ImageOps.fit(image, dimensions, Image.Resampling.LANCZOS, centering=focus)
    mask = Image.new("L", dimensions)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, dimensions[0] - 1, dimensions[1] - 1),
                                           radius=k(radius - inset), fill=255)
    slide.im.paste(image, (k(x + inset), k(y + inset)), mask)


def photo_story_title(slide, first, second, handwritten, width=560, size=80):
    slide.text(M - 4, 245, first, f(BOLD, fit(slide, first, BOLD, size, width)), NAVY)
    slide.text(M - 4, 340, second, f(BOLD, fit(slide, second, BOLD, size, width)), ORANGE)
    script = f(SIG, fit(slide, handwritten, SIG, 58, width - 15))
    slide.text(M, 435, handwritten, script, NAVY)
    swash(slide, M + 5, M + slide.width(handwritten, script), 455, ORANGE, 5)
