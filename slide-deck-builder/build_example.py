#!/usr/bin/env python3
"""Build the WeScale example slide deck."""

import json
import subprocess
import sys

PRES_ID = "YOUR_PRESENTATION_ID"  # create an empty Google Slides deck, paste its ID here
GWS = "/opt/homebrew/lib/node_modules/@googleworkspace/cli/bin/gws"

# Logo URLs
LOGO_BLACK = "https://lh3.googleusercontent.com/d/1jmmDLinww8sRmsJTNspfproiLx0dNEx5"
LOGO_WHITE = "https://lh3.googleusercontent.com/d/1T4HNXm0Mzsp_c5x9M-cC8Q-C9TvSM-CG"

# EMU helpers
def inches(n): return int(n * 914400)
def pt(n): return int(n * 12700)

# Colors
GREEN = {"red": 0, "green": 0.784, "blue": 0.325}  # #00c853
BLACK = {"red": 0, "green": 0, "blue": 0}
WHITE = {"red": 1, "green": 1, "blue": 1}

# Slide dimensions
SLIDE_W = 9144000  # 10 inches
SLIDE_H = 5143500  # 5.625 inches


def run_batch(requests):
    """Send a batchUpdate to the presentation."""
    payload = json.dumps({"requests": requests})
    result = subprocess.run(
        [GWS, "slides", "presentations", "batchUpdate",
         "--params", json.dumps({"presentationId": PRES_ID}),
         "--json", payload],
        capture_output=True, text=True
    )
    if result.returncode != 0:
        print(f"ERROR: {result.stderr}", file=sys.stderr)
        sys.exit(1)
    return json.loads(result.stdout)


def text_box(obj_id, text, left, top, width, height):
    """Create a text box shape."""
    return {
        "createShape": {
            "objectId": obj_id,
            "shapeType": "TEXT_BOX",
            "elementProperties": {
                "pageObjectId": obj_id.rsplit("_", 1)[0] if "_" in obj_id else obj_id.rsplit("txt", 1)[0],
                "size": {
                    "height": {"magnitude": height, "unit": "EMU"},
                    "width": {"magnitude": width, "unit": "EMU"}
                },
                "transform": {
                    "scaleX": 1, "scaleY": 1,
                    "translateX": left, "translateY": top,
                    "unit": "EMU"
                }
            }
        }
    }


def insert_text(obj_id, text):
    return {"insertText": {"objectId": obj_id, "text": text, "insertionIndex": 0}}


def style_text(obj_id, font_size, bold=False, italic=False, color=None, font="Poppins", start=0, end=None):
    """Style text in a text box."""
    style = {
        "fontFamily": font,
        "fontSize": {"magnitude": font_size, "unit": "PT"},
        "bold": bold,
        "italic": italic,
    }
    if color:
        style["foregroundColor"] = {"opaqueColor": {"rgbColor": color}}

    fields = "fontFamily,fontSize,bold,italic"
    if color:
        fields += ",foregroundColor"

    if end is not None:
        text_range = {"type": "FIXED_RANGE", "startIndex": start, "endIndex": end}
    else:
        text_range = {"type": "ALL"}

    return {
        "updateTextStyle": {
            "objectId": obj_id,
            "style": style,
            "fields": fields,
            "textRange": text_range
        }
    }


def para_style(obj_id, alignment="START"):
    return {
        "updateParagraphStyle": {
            "objectId": obj_id,
            "style": {"alignment": alignment},
            "fields": "alignment",
            "textRange": {"type": "ALL"}
        }
    }


def add_image(obj_id, page_id, url, left, top, width, height):
    return {
        "createImage": {
            "objectId": obj_id,
            "url": url,
            "elementProperties": {
                "pageObjectId": page_id,
                "size": {
                    "height": {"magnitude": height, "unit": "EMU"},
                    "width": {"magnitude": width, "unit": "EMU"}
                },
                "transform": {
                    "scaleX": 1, "scaleY": 1,
                    "translateX": left, "translateY": top,
                    "unit": "EMU"
                }
            }
        }
    }


def set_bg(page_id, color):
    return {
        "updatePageProperties": {
            "objectId": page_id,
            "pageProperties": {
                "pageBackgroundFill": {
                    "solidFill": {"color": {"rgbColor": color}}
                }
            },
            "fields": "pageBackgroundFill.solidFill.color"
        }
    }


def small_logo_black(page_id, img_id):
    """Small black logo in bottom-left corner."""
    return add_image(img_id, page_id, LOGO_BLACK,
                     inches(0.35), inches(4.85), inches(1.3), inches(0.45))


def small_logo_white(page_id, img_id):
    """Small white logo in bottom-left corner."""
    return add_image(img_id, page_id, LOGO_WHITE,
                     inches(0.35), inches(4.85), inches(1.3), inches(0.45))


# ============================================================
# BUILD THE DECK
# ============================================================

print("Step 1: Delete default slide and create all slides...")

# Delete the default blank slide, then create our 6 slides
requests = [
    {"deleteObject": {"objectId": "p"}},
]

slide_ids = ["slide_title", "slide_hero", "slide_headline", "slide_stat", "slide_list", "slide_cta"]
for sid in slide_ids:
    requests.append({
        "createSlide": {
            "objectId": sid,
            "slideLayoutReference": {"predefinedLayout": "BLANK"}
        }
    })

run_batch(requests)
print("  Created 6 blank slides.")

# ============================================================
# SLIDE 1: Title / Logo (Black Background)
# ============================================================
print("Step 2: Building title slide (black + big white logo)...")

requests = [
    set_bg("slide_title", BLACK),
    add_image("title_logo", "slide_title", LOGO_WHITE,
              inches(2.75), inches(1.8), inches(4.5), inches(1.6)),
]
run_batch(requests)

# ============================================================
# SLIDE 2: Hero Statement
# ============================================================
print("Step 3: Building hero statement slide...")

hero_text = "This wasn't luck. This was a system."
# "a system" will be green

requests = [
    set_bg("slide_hero", WHITE),
    # Main text box - centered
    {
        "createShape": {
            "objectId": "hero_txt",
            "shapeType": "TEXT_BOX",
            "elementProperties": {
                "pageObjectId": "slide_hero",
                "size": {
                    "height": {"magnitude": inches(2), "unit": "EMU"},
                    "width": {"magnitude": inches(8), "unit": "EMU"}
                },
                "transform": {
                    "scaleX": 1, "scaleY": 1,
                    "translateX": inches(1), "translateY": inches(1.5),
                    "unit": "EMU"
                }
            }
        }
    },
    insert_text("hero_txt", hero_text),
    style_text("hero_txt", 48, bold=True, color=BLACK),
    # Green accent on "a system."
    style_text("hero_txt", 48, bold=True, color=GREEN,
               start=hero_text.index("a system"), end=len(hero_text)),
    para_style("hero_txt", "CENTER"),
    # Small black logo bottom-left
    small_logo_black("slide_hero", "hero_logo"),
]
run_batch(requests)

# ============================================================
# SLIDE 3: Headline + Supporting Text
# ============================================================
print("Step 4: Building headline + supporting text slide...")

headline = "The 3-Step Brand Framework"
subtext = "Everything you need to go from zero to a profitable print-on-demand brand — without guessing, without trends, without a design degree."

requests = [
    set_bg("slide_headline", WHITE),
    # Headline
    {
        "createShape": {
            "objectId": "hl_title",
            "shapeType": "TEXT_BOX",
            "elementProperties": {
                "pageObjectId": "slide_headline",
                "size": {
                    "height": {"magnitude": inches(1.2), "unit": "EMU"},
                    "width": {"magnitude": inches(8), "unit": "EMU"}
                },
                "transform": {
                    "scaleX": 1, "scaleY": 1,
                    "translateX": inches(1), "translateY": inches(1),
                    "unit": "EMU"
                }
            }
        }
    },
    insert_text("hl_title", headline),
    style_text("hl_title", 42, bold=True, color=BLACK),
    # Green accent on "3-Step"
    style_text("hl_title", 42, bold=True, color=GREEN,
               start=headline.index("3-Step"), end=headline.index("3-Step") + len("3-Step")),
    # Subtext
    {
        "createShape": {
            "objectId": "hl_sub",
            "shapeType": "TEXT_BOX",
            "elementProperties": {
                "pageObjectId": "slide_headline",
                "size": {
                    "height": {"magnitude": inches(1.5), "unit": "EMU"},
                    "width": {"magnitude": inches(7.5), "unit": "EMU"}
                },
                "transform": {
                    "scaleX": 1, "scaleY": 1,
                    "translateX": inches(1), "translateY": inches(2.4),
                    "unit": "EMU"
                }
            }
        }
    },
    insert_text("hl_sub", subtext),
    style_text("hl_sub", 22, color=BLACK),
    # Small logo
    small_logo_black("slide_headline", "hl_logo"),
]
run_batch(requests)

# ============================================================
# SLIDE 4: Milestone / Stat
# ============================================================
print("Step 5: Building milestone/stat slide...")

stat_headline = "🛍️ $300,000 Sales Milestone"
stat_sub = "One of our community members hit $300K in total revenue — in under 18 months."

requests = [
    set_bg("slide_stat", WHITE),
    # Stat headline
    {
        "createShape": {
            "objectId": "stat_title",
            "shapeType": "TEXT_BOX",
            "elementProperties": {
                "pageObjectId": "slide_stat",
                "size": {
                    "height": {"magnitude": inches(1.2), "unit": "EMU"},
                    "width": {"magnitude": inches(8), "unit": "EMU"}
                },
                "transform": {
                    "scaleX": 1, "scaleY": 1,
                    "translateX": inches(1), "translateY": inches(1.2),
                    "unit": "EMU"
                }
            }
        }
    },
    insert_text("stat_title", stat_headline),
    style_text("stat_title", 40, bold=True, color=GREEN),
    # Supporting text
    {
        "createShape": {
            "objectId": "stat_sub",
            "shapeType": "TEXT_BOX",
            "elementProperties": {
                "pageObjectId": "slide_stat",
                "size": {
                    "height": {"magnitude": inches(1.2), "unit": "EMU"},
                    "width": {"magnitude": inches(7.5), "unit": "EMU"}
                },
                "transform": {
                    "scaleX": 1, "scaleY": 1,
                    "translateX": inches(1), "translateY": inches(2.6),
                    "unit": "EMU"
                }
            }
        }
    },
    insert_text("stat_sub", stat_sub),
    style_text("stat_sub", 22, color=BLACK),
    # Bold "under 18 months"
    style_text("stat_sub", 22, bold=True, color=BLACK,
               start=stat_sub.index("under 18 months"), end=stat_sub.index("under 18 months") + len("under 18 months")),
    # Small logo
    small_logo_black("slide_stat", "stat_logo"),
]
run_batch(requests)

# ============================================================
# SLIDE 5: List / Bullet
# ============================================================
print("Step 6: Building list/bullet slide...")

list_title = "What You'll Learn Today"
bullets = "1.  How to pick a niche that actually sells\n2.  The design system that doesn't require Photoshop\n3.  Our exact ad strategy for scaling to $10K/month\n4.  The community engine that keeps customers coming back"

requests = [
    set_bg("slide_list", WHITE),
    # Title
    {
        "createShape": {
            "objectId": "list_title",
            "shapeType": "TEXT_BOX",
            "elementProperties": {
                "pageObjectId": "slide_list",
                "size": {
                    "height": {"magnitude": inches(0.9), "unit": "EMU"},
                    "width": {"magnitude": inches(8), "unit": "EMU"}
                },
                "transform": {
                    "scaleX": 1, "scaleY": 1,
                    "translateX": inches(1), "translateY": inches(0.5),
                    "unit": "EMU"
                }
            }
        }
    },
    insert_text("list_title", list_title),
    style_text("list_title", 38, bold=True, color=BLACK),
    # Bullets
    {
        "createShape": {
            "objectId": "list_body",
            "shapeType": "TEXT_BOX",
            "elementProperties": {
                "pageObjectId": "slide_list",
                "size": {
                    "height": {"magnitude": inches(3.2), "unit": "EMU"},
                    "width": {"magnitude": inches(7.5), "unit": "EMU"}
                },
                "transform": {
                    "scaleX": 1, "scaleY": 1,
                    "translateX": inches(1), "translateY": inches(1.6),
                    "unit": "EMU"
                }
            }
        }
    },
    insert_text("list_body", bullets),
    style_text("list_body", 20, color=BLACK),
    # Small logo
    small_logo_black("slide_list", "list_logo"),
]
run_batch(requests)

# Now bold the key phrases in each bullet
bold_phrases = [
    "pick a niche that actually sells",
    "design system",
    "exact ad strategy",
    "community engine",
]
bold_requests = []
for phrase in bold_phrases:
    idx = bullets.index(phrase)
    bold_requests.append(
        style_text("list_body", 20, bold=True, color=BLACK,
                   start=idx, end=idx + len(phrase))
    )
    # Make the key word green
green_words = [
    ("niche", bullets.index("niche")),
    ("design system", bullets.index("design system")),
    ("ad strategy", bullets.index("ad strategy")),
    ("community engine", bullets.index("community engine")),
]
for word, idx in green_words:
    bold_requests.append(
        style_text("list_body", 20, bold=True, color=GREEN,
                   start=idx, end=idx + len(word))
    )

run_batch(bold_requests)

# ============================================================
# SLIDE 6: CTA
# ============================================================
print("Step 7: Building CTA slide...")

cta_headline = "Ready to Build Your Brand?"
cta_sub = "Join 500+ entrepreneurs inside the WeScale community and start building a real print-on-demand business today."
cta_action = "👉  Join WeScale Now"

requests = [
    set_bg("slide_cta", WHITE),
    # Headline
    {
        "createShape": {
            "objectId": "cta_title",
            "shapeType": "TEXT_BOX",
            "elementProperties": {
                "pageObjectId": "slide_cta",
                "size": {
                    "height": {"magnitude": inches(1.2), "unit": "EMU"},
                    "width": {"magnitude": inches(8), "unit": "EMU"}
                },
                "transform": {
                    "scaleX": 1, "scaleY": 1,
                    "translateX": inches(1), "translateY": inches(0.8),
                    "unit": "EMU"
                }
            }
        }
    },
    insert_text("cta_title", cta_headline),
    style_text("cta_title", 46, bold=True, color=BLACK),
    para_style("cta_title", "CENTER"),
    # Subtext
    {
        "createShape": {
            "objectId": "cta_sub",
            "shapeType": "TEXT_BOX",
            "elementProperties": {
                "pageObjectId": "slide_cta",
                "size": {
                    "height": {"magnitude": inches(1.2), "unit": "EMU"},
                    "width": {"magnitude": inches(7), "unit": "EMU"}
                },
                "transform": {
                    "scaleX": 1, "scaleY": 1,
                    "translateX": inches(1.5), "translateY": inches(2.2),
                    "unit": "EMU"
                }
            }
        }
    },
    insert_text("cta_sub", cta_sub),
    style_text("cta_sub", 20, color=BLACK),
    para_style("cta_sub", "CENTER"),
    # Bold "500+"
    style_text("cta_sub", 20, bold=True, color=GREEN,
               start=cta_sub.index("500+"), end=cta_sub.index("500+") + len("500+")),
    # CTA button-style text
    {
        "createShape": {
            "objectId": "cta_btn",
            "shapeType": "ROUND_RECTANGLE",
            "elementProperties": {
                "pageObjectId": "slide_cta",
                "size": {
                    "height": {"magnitude": inches(0.8), "unit": "EMU"},
                    "width": {"magnitude": inches(4), "unit": "EMU"}
                },
                "transform": {
                    "scaleX": 1, "scaleY": 1,
                    "translateX": inches(3), "translateY": inches(3.5),
                    "unit": "EMU"
                }
            }
        }
    },
    # Style the button shape with green fill
    {
        "updateShapeProperties": {
            "objectId": "cta_btn",
            "shapeProperties": {
                "shapeBackgroundFill": {
                    "solidFill": {"color": {"rgbColor": GREEN}}
                },
                "outline": {"outlineFill": {"solidFill": {"color": {"rgbColor": GREEN}}}}
            },
            "fields": "shapeBackgroundFill.solidFill.color,outline.outlineFill.solidFill.color"
        }
    },
    insert_text("cta_btn", cta_action),
    style_text("cta_btn", 24, bold=True, color=WHITE),
    para_style("cta_btn", "CENTER"),
    # Small logo
    small_logo_black("slide_cta", "cta_logo"),
]
run_batch(requests)

print()
print("Done! Your example deck is ready:")
print(f"https://docs.google.com/presentation/d/{PRES_ID}/edit")
