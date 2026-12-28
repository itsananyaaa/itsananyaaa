"""
Master SVG Visual Asset Generator for Ananya Biju's Profile README (Revision 3).
Features:
- Hero Banner with interactive Pixel Spotlight Hover Effect (pixels pop up and glow on mouse movement).
- Black/dark borders by default on all cards (only header has red accent); cards light up red on hover.
- 5K+ LinkedIn network & 10K+ impressions in Numbers Row.
- 100% Visual Cards for Organizations (TinkerHub CCE, CODe Tech Lead, Website Team, Newsletter, Outreach, Magazine).
- Sliding Clubs Carousel with custom vector logos (TinkerHub, CODe, GDG, FOSS, NDLI, Debate, Speech, Game Dev, Science, English).
- Complete Key Achievements Wall (including 1st Prize Ideathon, PFRDA IIT Kanpur, She Builds Tech 3.0 Pre-Incubation, Business Plan 3rd, Micropresentation 3rd, Synapse Debate 1st, Argument Arena 2nd).
- Events Coordinated Cards with professional language (IMMERSIVEA '26, Tech Bingo, VidGenesis, POSH Act).
- Hackathons, Ideathons & Conferences Cards.
- Enriched Technical Proficiencies (6 prioritized panels with all skills from prompt).
- Working Goodreads button with link to www.goodreads.com/ananyabiju.
"""

import os
import json
import base64
from pathlib import Path
from design_tokens import (
    COLOR_BG, COLOR_CARD, COLOR_BORDER, COLOR_BORDER_HOT, COLOR_RED_HOT, COLOR_RED_ACCENT,
    COLOR_RED_DEEP, COLOR_RED_MUTED, COLOR_WHITE, COLOR_GREY_MUTED, COLOR_GREY_CHIP,
    FONT_ANTON, FONT_INTER, REPO_ROOT
)
from svg_engine import text_path, measure_text

ASSETS_DIR = REPO_ROOT / "assets"
for folder in ["hero", "about", "stats", "work", "stack", "activity", "wins", "timeline", "offduty", "closing", "organizations", "clubs", "events", "hackathons"]:
    (ASSETS_DIR / folder).mkdir(parents=True, exist_ok=True)


def wrap_text_lines(font_path: str, text: str, size: float, max_width: float, tracking: float = 0.0, max_lines: int = 3) -> list[str]:
    """Word-wrap text using actual font metrics so text never overflows card borders."""
    words = text.split()
    if not words:
        return []
    lines: list[str] = []
    cur = words[0]
    for w in words[1:]:
        candidate = f"{cur} {w}"
        if measure_text(font_path, candidate, size, tracking=tracking) <= max_width:
            cur = candidate
        else:
            lines.append(cur)
            cur = w
            if len(lines) == max_lines - 1:
                break
    remaining_idx = sum(len(l.split()) for l in lines)
    tail = " ".join(words[remaining_idx:])
    if tail:
        if len(lines) == max_lines - 1 and measure_text(font_path, tail, size, tracking=tracking) > max_width:
            while tail and measure_text(font_path, tail + "...", size, tracking=tracking) > max_width:
                tail = tail[:-1].rstrip()
            tail = tail + "..."
        lines.append(tail)
    return lines


def render_wrapped_text(font_path: str, text: str, x: float, y: float, size: float, max_width: float,
                        line_height: float = 13.0, fill: str = COLOR_GREY_MUTED, tracking: float = 0.03,
                        max_lines: int = 2) -> str:
    lines = wrap_text_lines(font_path, text, size, max_width, tracking=tracking, max_lines=max_lines)
    return "\n".join(
        text_path(font_path, line, x, y + i * line_height, size, fill=fill, tracking=tracking)
        for i, line in enumerate(lines)
    )


def svg_wrapper(w: int, h: int, inner_xml: str, extra_defs: str = "") -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%">
  <defs>
    <style>
      @media (prefers-reduced-motion: reduce) {{
        .animated {{ animation: none !important; }}
      }}
      @keyframes spin {{
        0% {{ transform: rotate(0deg); }}
        100% {{ transform: rotate(360deg); }}
      }}
      @keyframes pulse {{
        0%, 100% {{ opacity: 1; transform: scale(1); }}
        50% {{ opacity: 0.35; transform: scale(0.92); }}
      }}
      .card-hover {{
        transition: stroke 0.25s ease, filter 0.25s ease;
        cursor: pointer;
      }}
      .card-hover:hover {{
        stroke: {COLOR_RED_HOT} !important;
        stroke-width: 1.5px !important;
        filter: drop-shadow(0 0 10px rgba(226, 35, 47, 0.5));
      }}
      .pixel {{
        fill: #0C0C0D;
        stroke: #161618;
        stroke-width: 0.5px;
        transition: fill 0.15s ease, stroke 0.15s ease, transform 0.2s cubic-bezier(0.34, 1.56, 0.64, 1);
        transform-box: fill-box;
        transform-origin: center;
      }}
      .pixel:hover {{
        fill: {COLOR_RED_HOT} !important;
        stroke: #FF6B75 !important;
        transform: scale(1.6) !important;
        filter: drop-shadow(0 0 8px rgba(226, 35, 47, 0.9));
      }}
    </style>
    {extra_defs}
  </defs>
  <rect width="100%" height="100%" fill="{COLOR_BG}"/>
  {inner_xml}
</svg>"""


# ==========================================
# 0. HERO BANNER (PIXEL SPOTLIGHT HOVER EFFECT)
# ==========================================
def generate_hero():
    w, h = 1000, 440
    portrait_path = ASSETS_DIR / "hero" / "portrait_original.png"
    if not portrait_path.exists():
        portrait_path = ASSETS_DIR / "hero" / "portrait_duotone.png"
    
    portrait_b64 = ""
    if portrait_path.exists():
        with open(portrait_path, "rb") as f:
            portrait_b64 = base64.b64encode(f.read()).decode("ascii")

    # Living Animated Pixel Spotlight Grid (25x20 grid)
    # Staggered SMIL wave animation sweeps across the card continuously in GitHub markdown
    pixel_size = 25
    pixel_xml = ""
    for px in range(0, w, pixel_size):
        for py in range(0, h, 20):
            delay = round(((px / 25 + py / 20) % 12) * 0.35, 2)
            pixel_xml += f"""<rect class="pixel" x="{px}" y="{py}" width="{pixel_size-1}" height="19">
        <animate attributeName="fill" values="#0E0E10;#E2232F;#0E0E10" dur="4.2s" begin="{delay}s" repeatCount="indefinite"/>
        <animate attributeName="stroke" values="#17171A;#FF6B75;#17171A" dur="4.2s" begin="{delay}s" repeatCount="indefinite"/>
      </rect>\n"""

    asterisk_svg = f"""
    <g transform="translate(940, 55)">
      <g class="animated" style="transform-origin: 0 0; animation: spin 20s linear infinite;">
        <line x1="0" y1="-22" x2="0" y2="22" stroke="{COLOR_RED_HOT}" stroke-width="4.5" stroke-linecap="round"/>
        <line x1="-19" y1="-11" x2="19" y2="11" stroke="{COLOR_RED_HOT}" stroke-width="4.5" stroke-linecap="round"/>
        <line x1="-19" y1="11" x2="19" y2="-11" stroke="{COLOR_RED_HOT}" stroke-width="4.5" stroke-linecap="round"/>
      </g>
    </g>
    """

    tag0 = text_path(FONT_INTER, "00 // PORTFOLIO PROFILE", 50, 45, 12, fill=COLOR_RED_HOT, tracking=0.15)
    tag1 = text_path(FONT_INTER, "CHRIST COLLEGE OF ENGINEERING // EST. 2024", 50, 68, 11, fill=COLOR_GREY_MUTED, tracking=0.12)
    tag2 = text_path(FONT_INTER, "IRINJALAKUDA, KERALA, INDIA", 50, 90, 11, fill=COLOR_GREY_MUTED, tracking=0.12)

    title_ananya = text_path(FONT_ANTON, "ANANYA", 50, 220, 130, fill="none", stroke=COLOR_WHITE, stroke_width=2.5, tracking=0.04)
    title_biju = text_path(FONT_ANTON, "BIJU", 50, 345, 130, fill=COLOR_RED_HOT, tracking=0.04)

    role_bg = f'<rect class="card-hover" x="50" y="375" width="388" height="34" rx="4" fill="{COLOR_CARD}" stroke="{COLOR_BORDER}" stroke-width="1"/>'
    role_live_dot = f'<circle cx="66" cy="392" r="4" fill="{COLOR_RED_HOT}" class="animated" style="animation: pulse 2s ease-in-out infinite;"/>'
    role_txt = text_path(FONT_INTER, "AI/ML // GENAI // BACKEND // DATA SYSTEMS", 78, 396, 10, fill=COLOR_WHITE, tracking=0.09)

    cgpa_pill = f'<rect class="card-hover" x="448" y="375" width="84" height="34" rx="4" fill="{COLOR_CARD}" stroke="{COLOR_BORDER}" stroke-width="1"/>'
    cgpa_txt = text_path(FONT_INTER, "10.00 GPA", 490, 396, 10, fill=COLOR_WHITE, anchor="middle", tracking=0.08)

    portrait_element = ""
    if portrait_b64:
        portrait_element = f"""
        <g transform="translate(560, 35)">
          <rect class="card-hover" x="0" y="0" width="390" height="375" rx="8" fill="{COLOR_CARD}" stroke="{COLOR_BORDER_HOT}" stroke-width="1.5"/>
          <circle cx="195" cy="180" r="150" fill="{COLOR_RED_DEEP}" opacity="0.2"/>
          <clipPath id="portrait-clip">
            <rect x="2" y="2" width="386" height="330" rx="7"/>
          </clipPath>
          <image href="data:image/png;base64,{portrait_b64}" x="5" y="5" width="380" height="325" preserveAspectRatio="xMidYMid slice" clip-path="url(#portrait-clip)"/>
          <line x1="0" y1="334" x2="390" y2="334" stroke="{COLOR_BORDER}" stroke-width="1"/>
          {text_path(FONT_INTER, "ANANYA BIJU // B.TECH CSE", 15, 358, 10, fill=COLOR_WHITE, tracking=0.12)}
          {text_path(FONT_INTER, "CSE '28 // KERALA", 268, 358, 10, fill=COLOR_RED_HOT, tracking=0.1)}
        </g>
        """

    headline_backing = f'<rect x="42" y="25" width="498" height="390" rx="8" fill="{COLOR_BG}" opacity="0.62"/>'

    inner = f"""
    <!-- Living Animated Pixel Spotlight Background Grid -->
    <g opacity="0.95">
      {pixel_xml}
    </g>
    {headline_backing}
    <line x1="50" y1="110" x2="520" y2="110" stroke="{COLOR_BORDER}" stroke-width="1"/>
    {tag0}
    {tag1}
    {tag2}
    {asterisk_svg}
    {title_ananya}
    {title_biju}
    {role_bg}
    {role_live_dot}
    {role_txt}
    {cgpa_pill}
    {cgpa_txt}
    {portrait_element}
    """
    svg = svg_wrapper(w, h, inner)
    (ASSETS_DIR / "hero" / "hero_banner.svg").write_text(svg)
    print("Generated hero_banner.svg with Living Pixel Spotlight Wave")


# ==========================================
# 0b. CONTINUOUS SLIDING TICKER
# ==========================================
def generate_marquee():
    w, h = 1000, 48
    items = "  *  1ST RUNNER-UP PFRDA x IIT KANPUR  *  1ST PRIZE DESIGN FOR HER  *  1ST PRIZE SEM 5 PROJECT EXPO  *  3RD PRIZE ART//CODE 2026  *  GUARDIAN WING PATENT FILED  *  10.00 / 10.00 CGPA  *  4X 10.00 SGPA  *  BEST PERFORMER GEC THRISSUR  *  AI/ML & BACKEND SYSTEMS  *  "
    w_text = measure_text(FONT_INTER, items, 13, tracking=0.18)
    t1 = text_path(FONT_INTER, items, 0, 30, 13, fill=COLOR_WHITE, tracking=0.18)
    t2 = text_path(FONT_INTER, items, w_text, 30, 13, fill=COLOR_WHITE, tracking=0.18)

    marquee_defs = f"""
      @keyframes marquee_loop {{
        0% {{ transform: translateX(0); }}
        100% {{ transform: translateX(-{w_text:.1f}px); }}
      }}
    """

    inner = f"""
    <line x1="0" y1="0.5" x2="{w}" y2="0.5" stroke="{COLOR_BORDER}" stroke-width="1"/>
    <line x1="0" y1="{h-0.5}" x2="{w}" y2="{h-0.5}" stroke="{COLOR_BORDER}" stroke-width="1"/>
    <g class="animated" style="animation: marquee_loop 24s linear infinite;">
      <animateTransform attributeName="transform" type="translate" from="0 0" to="-{w_text:.1f} 0" dur="24s" repeatCount="indefinite"/>
      {t1}
      {t2}
    </g>
    """
    svg = svg_wrapper(w, h, inner, extra_defs=marquee_defs)
    (ASSETS_DIR / "hero" / "marquee_strip.svg").write_text(svg)
    print("Generated marquee_strip.svg")


# ==========================================
# 1. ABOUT BENTO (BLACK BORDER BY DEFAULT)
# ==========================================
def generate_about():
    w, h = 1000, 320
    col1 = f"""
    <rect class="card-hover" x="30" y="20" width="300" height="270" rx="6" fill="{COLOR_CARD}" stroke="{COLOR_BORDER}" stroke-width="1"/>
    {text_path(FONT_INTER, "01 // ROLE & IDENTITY", 50, 50, 10.5, fill=COLOR_RED_HOT, tracking=0.15)}
    {text_path(FONT_ANTON, "BUILDER.", 50, 96, 38, fill=COLOR_WHITE, tracking=0.03)}
    {text_path(FONT_ANTON, "ENGINEER.", 50, 136, 38, fill=COLOR_RED_HOT, tracking=0.03)}
    <line x1="50" y1="158" x2="310" y2="158" stroke="{COLOR_BORDER}" stroke-width="1"/>
    {text_path(FONT_INTER, "B.TECH COMPUTER SCIENCE (2024-28)", 50, 184, 10.5, fill=COLOR_WHITE, tracking=0.07)}
    {text_path(FONT_INTER, "Christ College of Engineering, Kerala", 50, 206, 10.5, fill=COLOR_GREY_MUTED, tracking=0.04)}
    {text_path(FONT_INTER, "AI/ML, GenAI, Backend & Data Systems.", 50, 234, 10.5, fill=COLOR_GREY_MUTED, tracking=0.04)}
    {text_path(FONT_INTER, "Research-oriented problem solver.", 50, 256, 10.5, fill=COLOR_GREY_MUTED, tracking=0.04)}
    """

    col2 = f"""
    <rect class="card-hover" x="350" y="20" width="300" height="270" rx="6" fill="{COLOR_CARD}" stroke="{COLOR_BORDER}" stroke-width="1"/>
    {text_path(FONT_INTER, "02 // ACADEMIC STANDING", 370, 50, 10.5, fill=COLOR_RED_HOT, tracking=0.15)}
    {text_path(FONT_ANTON, "10.00", 370, 126, 68, fill=COLOR_WHITE, tracking=0.02)}
    {text_path(FONT_INTER, "/ 10.00 CGPA", 522, 120, 14, fill=COLOR_RED_HOT, tracking=0.06)}
    <line x1="370" y1="158" x2="630" y2="158" stroke="{COLOR_BORDER}" stroke-width="1"/>
    {text_path(FONT_INTER, "4 CONSECUTIVE 10.00 SGPA SEMESTERS", 370, 184, 10, fill=COLOR_WHITE, tracking=0.06)}
    {text_path(FONT_INTER, "Class XII: 96.8%  //  Class X: 96.6%", 370, 208, 10.5, fill=COLOR_GREY_MUTED, tracking=0.04)}
    {text_path(FONT_INTER, "Technical Lead @ CODe (~1 Year)", 370, 234, 10.5, fill=COLOR_GREY_MUTED, tracking=0.04)}
    {text_path(FONT_INTER, "Core Volunteer @ TinkerHub CCE", 370, 256, 10.5, fill=COLOR_GREY_MUTED, tracking=0.04)}
    """

    chips = [
        ("AI / ML", 690, 148),
        ("GENAI & RAG", 772, 148),
        ("BACKEND", 690, 186),
        ("DATA SYSTEMS", 784, 186),
        ("VISION", 690, 224),
        ("DEBATE", 770, 224),
    ]
    chip_xml = ""
    for label, cx, cy in chips:
        tw = measure_text(FONT_INTER, label, 9.5, tracking=0.09)
        chip_xml += f"""
        <rect x="{cx}" y="{cy}" width="{tw+20}" height="28" rx="14" fill="{COLOR_GREY_CHIP}" stroke="{COLOR_BORDER}" stroke-width="1"/>
        {text_path(FONT_INTER, label, cx+10, cy+18, 9.5, fill=COLOR_WHITE, tracking=0.09)}
        """

    col3 = f"""
    <rect class="card-hover" x="670" y="20" width="300" height="270" rx="6" fill="{COLOR_CARD}" stroke="{COLOR_BORDER}" stroke-width="1"/>
    {text_path(FONT_INTER, "03 // FOCUS & ROOTS", 690, 50, 10.5, fill=COLOR_RED_HOT, tracking=0.15)}
    {text_path(FONT_INTER, "LANGUAGES: EN / HI / ML / ES", 690, 82, 10.5, fill=COLOR_WHITE, tracking=0.07)}
    {text_path(FONT_INTER, "BASE: IRINJALAKUDA, KERALA", 690, 106, 10.5, fill=COLOR_GREY_MUTED, tracking=0.07)}
    <line x1="690" y1="128" x2="950" y2="128" stroke="{COLOR_BORDER}" stroke-width="1"/>
    {chip_xml}
    """

    inner = f"{col1}\n{col2}\n{col3}"
    svg = svg_wrapper(w, h, inner)
    (ASSETS_DIR / "about" / "about_bento.svg").write_text(svg)
    print("Generated about_bento.svg")


# ==========================================
# 2. NUMBERS STATS (INCLUDES 5K+ LINKEDIN)
# ==========================================
def generate_numbers():
    w, h = 1000, 156
    stats = [
        ("10.00", "CGPA", "4X 10.00 SGPA SEMESTERS", 30),
        ("1", "PATENT FILED", "APPLICATION NO. 202641048328", 270),
        ("5K+", "LINKEDIN", "NETWORK // 10K+ IMPRESSIONS", 510),
        ("7", "PROGRAMMES", "INTERNSHIP & TRAINING", 750),
    ]

    tiles = ""
    for val, unit, caption, x in stats:
        tiles += f"""
        <g transform="translate({x}, 15)">
          <rect class="card-hover" x="0" y="0" width="220" height="130" rx="6" fill="{COLOR_CARD}" stroke="{COLOR_BORDER}" stroke-width="1"/>
          {text_path(FONT_ANTON, val, 20, 72, 54, fill=COLOR_WHITE, tracking=0.02)}
          {text_path(FONT_INTER, unit, 20, 95, 12, fill=COLOR_RED_HOT, tracking=0.15)}
          <line x1="20" y1="104" x2="200" y2="104" stroke="{COLOR_BORDER}" stroke-width="1"/>
          {text_path(FONT_INTER, caption, 20, 118, 9, fill=COLOR_GREY_MUTED, tracking=0.1)}
        </g>
        """

    svg = svg_wrapper(w, h, tiles)
    (ASSETS_DIR / "stats" / "numbers_row.svg").write_text(svg)
    print("Generated numbers_row.svg with 5K+ LinkedIn network")


# ==========================================
# 3. ORGANIZATIONS (FULL CARD FORMAT)
# ==========================================
def generate_organizations():
    w, h = 1000, 232
    orgs = [
        ("CODE ASSOCIATION", "TECH LEAD // ~1 YEAR", "Systems labs, workshops & technical initiatives."),
        ("CODE ASSOCIATION", "CONTENT WRITER", "Current team member writing technical content."),
        ("TINKERHUB CCE", "CORE VOLUNTEER", "Peer learning, hackathons & campus outreach."),
        ("CCE WEBSITE TEAM", "WEB CONTRIBUTOR", "Design & development support for web portals."),
        ("CCE NEWSLETTER", "EDITORIAL TEAM", "Curating student milestones & tech stories."),
        ("CCE OUTREACH TEAM", "OUTREACH TEAM", "Coordinating with external tech communities."),
        ("CCE TECH MAGAZINE", "MAGAZINE TEAM", "Contributing to annual technical publication."),
        ("STUDENT COMMUNITIES", "EVENT SUPPORT", "Logistics & coordination across campus events."),
    ]

    cards = ""
    col_w = 224
    row_h = 94
    x_gap = 16
    y_gap = 16
    start_x = 30
    start_y = 14

    for i, (org, role, desc) in enumerate(orgs):
        col = i % 4
        row = i // 4
        x = start_x + col * (col_w + x_gap)
        y = start_y + row * (row_h + y_gap)

        cards += f"""
        <g transform="translate({x}, {y})">
          <rect class="card-hover" x="0" y="0" width="{col_w}" height="{row_h}" rx="6" fill="{COLOR_CARD}" stroke="{COLOR_BORDER}" stroke-width="1"/>
          {text_path(FONT_INTER, role, 14, 22, 8.5, fill=COLOR_RED_HOT, tracking=0.11)}
          {text_path(FONT_ANTON, org, 14, 44, 15.5, fill=COLOR_WHITE, tracking=0.025)}
          {render_wrapped_text(FONT_INTER, desc, 14, 62, 8.5, max_width=col_w-28, line_height=11.5, fill=COLOR_GREY_MUTED, tracking=0.02, max_lines=2)}
        </g>
        """

    svg = svg_wrapper(w, h, cards)
    (ASSETS_DIR / "organizations" / "orgs_cards.svg").write_text(svg)
    print("Generated orgs_cards.svg with wrapped text and accurate roles")


# ==========================================
# 4. CLUBS SLIDING CAROUSEL (WITH VECTOR EMBLEMS)
# ==========================================
def generate_clubs():
    w, h = 1000, 130
    clubs = [
        ("TINKERHUB CCE", "TECH COMMUNITY", "wrench"),
        ("COMMUNITY OF DEVS", "DEPARTMENT DEVS", "terminal"),
        ("GOOGLE DEV GROUP", "GDG CAMPUS", "brackets"),
        ("FOSS CLUB", "OPEN SOURCE", "branch"),
        ("NDLI CLUB", "DIGITAL LIBRARY", "book"),
        ("DEBATE CLUB", "ORATORY & RHETORIC", "podium"),
        ("SPEECH CLUB", "COMMUNICATION", "mic"),
        ("GAME DEV CLUB", "SIMULATION & PLAY", "gamepad"),
        ("SCIENCE CLUB", "INNOVATION & LABS", "atom"),
        ("ENGLISH CLUB", "LITERATURE & ARTS", "quill"),
    ]

    def draw_emblem(kind, cx, cy):
        if kind == "terminal":
            return f'<text x="{cx}" y="{cy+5}" fill="{COLOR_RED_HOT}" font-family="monospace" font-weight="bold" font-size="16" text-anchor="middle">&gt;_</text>'
        elif kind == "brackets":
            return f'<text x="{cx}" y="{cy+5}" fill="{COLOR_RED_HOT}" font-family="monospace" font-weight="bold" font-size="16" text-anchor="middle">{{ }}</text>'
        elif kind == "atom":
            return f'<circle cx="{cx}" cy="{cy}" r="3" fill="{COLOR_RED_HOT}"/><ellipse cx="{cx}" cy="{cy}" rx="10" ry="4" fill="none" stroke="{COLOR_RED_HOT}" stroke-width="1" transform="rotate(30 {cx} {cy})"/><ellipse cx="{cx}" cy="{cy}" rx="10" ry="4" fill="none" stroke="{COLOR_RED_HOT}" stroke-width="1" transform="rotate(-30 {cx} {cy})"/>'
        elif kind == "gamepad":
            return f'<rect x="{cx-9}" y="{cy-5}" width="18" height="10" rx="3" fill="none" stroke="{COLOR_RED_HOT}" stroke-width="1.2"/><circle cx="{cx-4}" cy="{cy}" r="1.5" fill="{COLOR_RED_HOT}"/><circle cx="{cx+4}" cy="{cy}" r="1.5" fill="{COLOR_RED_HOT}"/>'
        elif kind == "branch":
            return f'<circle cx="{cx-5}" cy="{cy-4}" r="2.5" fill="{COLOR_RED_HOT}"/><circle cx="{cx+5}" cy="{cy+4}" r="2.5" fill="{COLOR_RED_HOT}"/><line x1="{cx-5}" y1="{cy-4}" x2="{cx+5}" y2="{cy+4}" stroke="{COLOR_RED_HOT}" stroke-width="1.2"/>'
        elif kind == "podium":
            return f'<rect x="{cx-7}" y="{cy-3}" width="14" height="8" rx="1" fill="none" stroke="{COLOR_RED_HOT}" stroke-width="1.2"/><line x1="{cx}" y1="{cy+5}" x2="{cx}" y2="{cy+8}" stroke="{COLOR_RED_HOT}" stroke-width="1.2"/>'
        elif kind == "mic":
            return f'<rect x="{cx-3}" y="{cy-6}" width="6" height="8" rx="3" fill="none" stroke="{COLOR_RED_HOT}" stroke-width="1.2"/><path d="M{cx-6} {cy-1} A6 6 0 0 0 {cx+6} {cy-1}" fill="none" stroke="{COLOR_RED_HOT}" stroke-width="1.2"/><line x1="{cx}" y1="{cy+5}" x2="{cx}" y2="{cy+8}" stroke="{COLOR_RED_HOT}" stroke-width="1.2"/>'
        elif kind == "book":
            return f'<path d="M{cx-8} {cy-5} Q{cx} {cy-2} {cx+8} {cy-5} L{cx+8} {cy+5} Q{cx} {cy+8} {cx-8} {cy+5} Z" fill="none" stroke="{COLOR_RED_HOT}" stroke-width="1.2"/>'
        elif kind == "quill":
            return f'<path d="M{cx+6} {cy-7} Q{cx-2} {cy} {cx-6} {cy+7} L{cx-4} {cy+4} Z" fill="{COLOR_RED_HOT}"/>'
        else:
            return f'<circle cx="{cx}" cy="{cy}" r="5" fill="none" stroke="{COLOR_RED_HOT}" stroke-width="1.5"/><circle cx="{cx}" cy="{cy}" r="2" fill="{COLOR_RED_HOT}"/>'

    card_w = 175
    spacing = 15
    total_w = len(clubs) * (card_w + spacing)

    def render_row(offset_x):
        xml = ""
        for i, (name, tag, emblem) in enumerate(clubs):
            cx = offset_x + i * (card_w + spacing)
            icon_xml = draw_emblem(emblem, cx + card_w/2, 34)
            xml += f"""
            <g transform="translate({cx}, 10)">
              <rect class="card-hover" x="0" y="0" width="{card_w}" height="105" rx="6" fill="{COLOR_CARD}" stroke="{COLOR_BORDER}" stroke-width="1"/>
              {icon_xml}
              {text_path(FONT_ANTON, name, card_w/2, 68, 14, fill=COLOR_WHITE, anchor="middle", tracking=0.03)}
              {text_path(FONT_INTER, tag, card_w/2, 88, 8.5, fill=COLOR_RED_HOT, anchor="middle", tracking=0.1)}
            </g>
            """
        return xml

    clubs_defs = f"""
      @keyframes clubs_loop {{
        0% {{ transform: translateX(0); }}
        100% {{ transform: translateX(-{total_w}px); }}
      }}
    """

    inner = f"""
    <g class="animated" style="animation: clubs_loop 26s linear infinite;">
      <animateTransform attributeName="transform" type="translate" from="0 0" to="-{total_w} 0" dur="26s" repeatCount="indefinite"/>
      {render_row(0)}
      {render_row(total_w)}
    </g>
    """
    svg = svg_wrapper(w, h, inner, extra_defs=clubs_defs)
    (ASSETS_DIR / "clubs" / "clubs_sliding.svg").write_text(svg)
    print("Generated clubs_sliding.svg")


# ==========================================
# 5. WORK / ALL PROJECTS AS CARDS
# ==========================================
def generate_all_project_cards():
    gw_w, gw_h = 1000, 218
    gw_inner = f"""
    <rect class="card-hover" x="30" y="14" width="940" height="190" rx="8" fill="{COLOR_CARD}" stroke="{COLOR_BORDER}" stroke-width="1"/>
    <rect x="50" y="34" width="290" height="26" rx="4" fill="{COLOR_RED_MUTED}" stroke="{COLOR_RED_HOT}" stroke-width="1"/>
    {text_path(FONT_INTER, "PATENT APPLICATION FILED // APR 2026", 62, 51, 9.5, fill=COLOR_WHITE, tracking=0.11)}

    {text_path(FONT_ANTON, "GUARDIAN WING", 50, 108, 46, fill=COLOR_WHITE, tracking=0.04)}
    {text_path(FONT_INTER, "COLLABORATIVE FLEET INTELLIGENCE SYSTEM  //  INDIAN PATENT APP. NO. 202641048328", 50, 134, 10.5, fill=COLOR_RED_HOT, tracking=0.09)}
    {text_path(FONT_INTER, "Application filed (not granted). Distributed vehicle coordination, low-latency telemetry, and edge safety intelligence.", 50, 158, 10.5, fill=COLOR_GREY_MUTED, tracking=0.03)}

    <rect x="50" y="170" width="84" height="22" rx="11" fill="{COLOR_GREY_CHIP}" stroke="{COLOR_BORDER}" stroke-width="0.9"/>
    {text_path(FONT_INTER, "EDGE AI", 92, 184, 8.5, fill=COLOR_WHITE, anchor="middle", tracking=0.1)}

    <rect x="142" y="170" width="100" height="22" rx="11" fill="{COLOR_GREY_CHIP}" stroke="{COLOR_BORDER}" stroke-width="0.9"/>
    {text_path(FONT_INTER, "TELEMETRY", 192, 184, 8.5, fill=COLOR_WHITE, anchor="middle", tracking=0.1)}

    <rect x="250" y="170" width="142" height="22" rx="11" fill="{COLOR_GREY_CHIP}" stroke="{COLOR_BORDER}" stroke-width="0.9"/>
    {text_path(FONT_INTER, "DISTRIBUTED FLEET", 321, 184, 8.5, fill=COLOR_WHITE, anchor="middle", tracking=0.1)}

    <g transform="translate(860, 109)">
      <circle cx="0" cy="0" r="46" fill="none" stroke="{COLOR_BORDER}" stroke-width="1"/>
      <circle cx="0" cy="0" r="30" fill="none" stroke="{COLOR_RED_HOT}" stroke-width="1.5" stroke-dasharray="4, 4"/>
      <circle cx="0" cy="0" r="6" fill="{COLOR_RED_HOT}"/>
    </g>
    """
    (ASSETS_DIR / "work" / "card_guardian_wing.svg").write_text(svg_wrapper(gw_w, gw_h, gw_inner))

    # 18 public-repo projects = 6 perfectly balanced rows of 3 cards
    # Ordered by technical depth, impact, and flagship priority
    projects = [
        # Row 1: Top Flagships
        ("card_roamio.svg", "01", "ROAMIO", "FULL-STACK / MAPS", "Global travel planner with deterministic k-means++ itineraries, MapLibre maps & 3D globe.", "LIVE DEPLOYMENT // VERCEL", ["NEXT.JS", "TYPESCRIPT", "SUPABASE"]),
        ("card_silentindex.svg", "02", "THE SILENCE INDEX", "HERITAGE / AUDIT", "Heritage documentation auditing exposing coverage gaps with provenance & spatial maps.", "3RD PRIZE ART//CODE '26 // TEAM OF 2", ["NEXT.JS", "FASTAPI", "SQLITE"]),
        ("card_drugrecall.svg", "03", "DRUG RECALL MONITOR", "AGENTIC SAFETY", "Bounded workflow screening medicines vs CDSCO & US FDA recalls with human approval.", "25 TESTS // NOT MEDICAL ADVICE", ["FASTAPI", "REACT", "SQLALCHEMY"]),
        # Row 2: Flagships
        ("card_nps.svg", "04", "NPS SAATHI", "RAG / FINTECH", "Pension policy Q&A (FAISS RAG), Monte Carlo projections & multilingual voice prototype.", "1ST RUNNER-UP PFRDA // BACKEND", ["PYTHON", "FASTAPI", "FAISS"]),
        ("card_aegis.svg", "05", "AEGIS.DV", "HEALTH ANALYTICS", "Hospital ops analytics on 101,766 encounters across 4 Tableau dashboards & KPI checks.", "INFOSYS 7.0 // 22 TESTS (SOLO)", ["PYTHON", "PANDAS", "TABLEAU"]),
        ("card_roadsense.svg", "06", "ROADSENSE AI", "COMPUTER VISION", "Road-damage detection & inspection-priority platform built around RDD2022.", "1ST PRIZE SEM 5 PROJECT EXPO", ["PYTHON", "PYTORCH", "YOLO"]),
        # Row 3: AI/ML & Security
        ("card_lucralens.svg", "07", "LUCRALENS AI", "AI & ML", "Corporate revenue regression explorer built with Random Forest in Streamlit.", "ACADEMIC / ML PROTOTYPE", ["PYTHON", "SCIKIT-LEARN", "STREAMLIT"]),
        ("card_nids.svg", "08", "NETWORK INTRUSION AI", "SECURITY & ML", "Network attack classifier paired with plain-language AI-generated explanations.", "RANDOM FOREST // SECURITY", ["PYTHON", "SCIKIT-LEARN", "NLP"]),
        ("card_modis.svg", "09", "DEFORESTATION ML", "REMOTE SENSING", "Satellite-based forest cover change analysis using MODIS geospatial datasets.", "SHELL x EDUNET // AICTE", ["PYTHON", "PANDAS", "MODIS"]),
        # Row 4: Web & APIs
        ("card_pocketplans.svg", "10", "POCKET PLANS", "APIS & ROUTING", "Travel itinerary planner combining Geoapify places and OpenWeatherMap forecasts.", "API INTEGRATION PROTOTYPE", ["FASTAPI", "GEOAPIFY", "WEATHER"]),
        ("card_foodsync.svg", "11", "FOODSYNC / FOODHUB", "BACKEND DEV", "Smart restaurant management & ordering workflows powered by REST endpoints.", "FULL-STACK WEB APP", ["JAVA", "SPRING BOOT", "REST"]),
        ("card_noteverse.svg", "12", "NOTEVERSE", "UI & STATE", "Lightweight browser notes organizer with interactive DOM and local persistence.", "FRONTEND PROJECT", ["JAVASCRIPT", "HTML5", "CSS3"]),
        # Row 5: Applied ML & Vision
        ("card_cloak.svg", "13", "INVISIBILITY CLOAK", "COMPUTER VISION", "Real-time HSV color masking and background replacement pipeline using OpenCV.", "OPENCV EXPERIMENT", ["PYTHON", "OPENCV", "NUMPY"]),
        ("card_salary.svg", "14", "SALARY PREDICTOR", "REGRESSION ML", "Interactive compensation regression explorer built for empirical role datasets.", "IBM SKILLSBUILD PROJECT", ["PYTHON", "STREAMLIT", "PANDAS"]),
        ("card_fitplan.svg", "15", "FITPLAN.AI", "HEALTH ML", "Personalized fitness analytics & tracking capstone for Infosys Springboard.", "COLLABORATIVE PROJECT", ["PYTHON", "SCIKIT-LEARN", "JUPYTER"]),
        # Row 6: Foundations & Labs
        ("card_keylogger.svg", "16", "KEYLOGGER LAB", "SECURITY LAB", "Controlled keystroke telemetry capture tool for defensive security study.", "VOIS x EDUNET // AICTE", ["PYTHON", "PYNPUT", "LINUX"]),
        ("card_diabetes.svg", "17", "DIABETES PREDICTOR", "CLINICAL ML", "Risk classification workflow trained on structured clinical feature vectors.", "EDUCATIONAL PROTOTYPE", ["PYTHON", "SCIKIT-LEARN", "STREAMLIT"]),
        ("card_quiz.svg", "18", "ELOQUENT QUIZ APP", "FRONTEND DEV", "Interactive responsive quiz interface engineered with vanilla HTML, CSS & JS.", "AICTE FWD PROJECT", ["HTML5", "CSS3", "JAVASCRIPT"]),
    ]

    w, h = 310, 198
    for filename, idx, title, category, blurb, badge, chips in projects:
        # Auto-fit Anton title within 278px
        title_size = 20
        while title_size > 15 and measure_text(FONT_ANTON, title, title_size, tracking=0.03) > 276:
            title_size -= 1

        chip_xml = ""
        cx = 16
        for c in chips:
            cw = measure_text(FONT_INTER, c, 8, tracking=0.07) + 14
            if cx + cw > 294:
                break
            chip_xml += f"""
            <rect x="{cx}" y="156" width="{cw:.1f}" height="22" rx="4" fill="{COLOR_GREY_CHIP}" stroke="{COLOR_BORDER}" stroke-width="0.8"/>
            {text_path(FONT_INTER, c, cx + cw/2, 170, 8, fill=COLOR_WHITE, anchor="middle", tracking=0.07)}
            """
            cx += cw + 6

        wrapped_blurb = render_wrapped_text(
            FONT_INTER, blurb, 16, 91, 9, max_width=278, line_height=13.5,
            fill=COLOR_GREY_MUTED, tracking=0.025, max_lines=2
        )

        # Distinguish verified live badge color
        badge_fill = COLOR_RED_HOT if ("LIVE" in badge or "1ST" in badge or "3RD" in badge) else COLOR_WHITE

        inner = f"""
        <rect class="card-hover" x="4" y="4" width="302" height="190" rx="6" fill="{COLOR_CARD}" stroke="{COLOR_BORDER}" stroke-width="1"/>
        <line x1="4" y1="34" x2="306" y2="34" stroke="{COLOR_BORDER}" stroke-width="1"/>
        {text_path(FONT_INTER, f"PROJECT // {idx}", 16, 23, 8.5, fill=COLOR_RED_HOT, tracking=0.14)}
        {text_path(FONT_INTER, category, 294, 23, 8, fill=COLOR_GREY_MUTED, anchor="end", tracking=0.09)}

        {text_path(FONT_ANTON, title, 16, 65, title_size, fill=COLOR_WHITE, tracking=0.03)}
        {wrapped_blurb}

        <line x1="16" y1="122" x2="294" y2="122" stroke="{COLOR_BORDER}" stroke-width="0.8"/>
        {text_path(FONT_INTER, badge, 16, 141, 8, fill=badge_fill, tracking=0.08)}
        {chip_xml}
        """
        (ASSETS_DIR / "work" / filename).write_text(svg_wrapper(w, h, inner))
        print(f"Generated {filename}")

    # Additional academic/hardware works without standalone public repos
    add_w, add_h = 1000, 148
    add_items = [
        ("SYSTEMS LAB", "CACHE PERFORMANCE ANALYSIS", "Cache simulator evaluating LRU & Random replacement and CPI metrics using Ripes.", ["RIPES", "ASSEMBLY", "CACHE"]),
        ("DATABASE // ONGOING", "PHARMACY MANAGEMENT SYSTEM", "Relational inventory, supplier & sales transaction DBMS under active development.", ["SQL", "SCHEMA DESIGN", "DBMS"]),
        ("HARDWARE & IOT", "WIRELESS POWER TRANSFER", "Inductive coupling contactless energy transfer prototype built for hardware lab.", ["INDUCTIVE", "HARDWARE", "IOT"]),
    ]
    add_xml = f'{text_path(FONT_INTER, "ADDITIONAL ACADEMIC & HARDWARE WORKS  //  NO STANDALONE PUBLIC REPOSITORY", 30, 22, 9.5, fill=COLOR_RED_HOT, tracking=0.13)}'
    for i, (cat, title, desc, chips) in enumerate(add_items):
        x = 30 + i * 320
        tw_chip_x = 16
        c_xml = ""
        for c in chips:
            cw = measure_text(FONT_INTER, c, 7.5, tracking=0.07) + 12
            c_xml += f"""
            <rect x="{tw_chip_x}" y="82" width="{cw:.1f}" height="19" rx="4" fill="{COLOR_GREY_CHIP}" stroke="{COLOR_BORDER}" stroke-width="0.8"/>
            {text_path(FONT_INTER, c, tw_chip_x + cw/2, 94.5, 7.5, fill=COLOR_WHITE, anchor="middle", tracking=0.07)}
            """
            tw_chip_x += cw + 5
        add_xml += f"""
        <g transform="translate({x}, 32)">
          <rect class="card-hover" x="0" y="0" width="300" height="108" rx="6" fill="{COLOR_CARD}" stroke="{COLOR_BORDER}" stroke-width="1"/>
          {text_path(FONT_INTER, cat, 16, 20, 8, fill=COLOR_GREY_MUTED, tracking=0.11)}
          {text_path(FONT_ANTON, title, 16, 42, 16, fill=COLOR_WHITE, tracking=0.02)}
          {render_wrapped_text(FONT_INTER, desc, 16, 58, 8.5, max_width=268, line_height=11.5, fill=COLOR_GREY_MUTED, tracking=0.02, max_lines=2)}
          {c_xml}
        </g>
        """
    (ASSETS_DIR / "work" / "additional_works.svg").write_text(svg_wrapper(add_w, add_h, add_xml))
    print("Generated additional_works.svg")

    # Featured 2-column Live Vercel Web Experiences (Pastalicious & Smrithi & Ved Invitation)
    featured_web = [
        (
            "card_pastalicious.svg",
            "07",
            "PASTALICIOUS",
            "UI/UX // FULL-STACK",
            "Editorial Italian pasta atelier & reservation platform with GSAP scroll choreography, Framer Motion, Zustand & serverless APIs.",
            "LIVE ON VERCEL // SOLO PROJECT",
            ["REACT 18", "TYPESCRIPT", "GSAP", "TAILWIND", "VERCEL"],
        ),
        (
            "card_invitation.svg",
            "08",
            "SMRITHI & VED",
            "3D WEB // NEXT.JS",
            "Scroll-choreographed 3D Guruvayur Kerala wedding invitation & interactive cinema built with React Three Fiber.",
            "LIVE ON VERCEL // SOLO PROJECT",
            ["NEXT.JS 15", "REACT 19", "THREE.JS", "TYPESCRIPT", "TAILWIND"],
        ),
    ]
    fw, fh = 470, 190
    for filename, idx, title, category, blurb, badge, chips in featured_web:
        chip_xml = ""
        cx = 20
        for c in chips:
            cw = measure_text(FONT_INTER, c, 8, tracking=0.07) + 14
            if cx + cw > fw - 20:
                break
            chip_xml += f"""
            <rect x="{cx}" y="148" width="{cw:.1f}" height="22" rx="4" fill="{COLOR_GREY_CHIP}" stroke="{COLOR_BORDER}" stroke-width="0.8"/>
            {text_path(FONT_INTER, c, cx + cw/2, 162, 8, fill=COLOR_WHITE, anchor="middle", tracking=0.07)}
            """
            cx += cw + 6

        inner = f"""
        <rect class="card-hover" x="4" y="4" width="{fw-8}" height="{fh-8}" rx="6" fill="{COLOR_CARD}" stroke="{COLOR_BORDER}" stroke-width="1"/>
        <line x1="4" y1="34" x2="{fw-4}" y2="34" stroke="{COLOR_BORDER}" stroke-width="1"/>
        {text_path(FONT_INTER, f"PROJECT // {idx}", 20, 23, 8.5, fill=COLOR_RED_HOT, tracking=0.14)}
        {text_path(FONT_INTER, category, fw-20, 23, 8, fill=COLOR_GREY_MUTED, anchor="end", tracking=0.09)}

        {text_path(FONT_ANTON, title, 20, 68, 25, fill=COLOR_WHITE, tracking=0.03)}
        {render_wrapped_text(FONT_INTER, blurb, 20, 92, 9.2, max_width=fw-40, line_height=13.5, fill=COLOR_GREY_MUTED, tracking=0.02, max_lines=2)}

        <line x1="20" y1="120" x2="{fw-20}" y2="120" stroke="{COLOR_BORDER}" stroke-width="0.8"/>
        {text_path(FONT_INTER, badge, 20, 138, 8.2, fill=COLOR_RED_HOT, tracking=0.08)}
        {chip_xml}
        """
        (ASSETS_DIR / "work" / filename).write_text(svg_wrapper(fw, fh, inner))
        print(f"Generated {filename}")

    # Dedicated consistent Pill Buttons for Repo, Live Demo & Vercel
    buttons_work = [
        ("btn_repo.svg", "GITHUB REPO", 108, COLOR_BORDER, COLOR_WHITE),
        ("btn_live.svg", "LIVE DEMO", 108, COLOR_BORDER_HOT, COLOR_RED_HOT),
        ("btn_vercel.svg", "VERCEL LIVE", 108, COLOR_BORDER_HOT, COLOR_RED_HOT),
    ]
    for fname, lbl, bw, bc, tc in buttons_work:
        bh = 26
        btn_xml = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {bw} {bh}" width="{bw}" height="{bh}">
  <defs>
    <style>
      .btn {{ transition: all 0.2s ease; cursor: pointer; }}
      .btn:hover {{ stroke: {COLOR_RED_HOT} !important; filter: drop-shadow(0 0 6px rgba(226, 35, 47, 0.7)); }}
    </style>
  </defs>
  <rect class="btn" x="1" y="1" width="{bw-2}" height="{bh-2}" rx="4" fill="{COLOR_CARD}" stroke="{bc}" stroke-width="1"/>
  {text_path(FONT_INTER, lbl, bw/2, 16.5, 8.5, fill=tc, anchor="middle", tracking=0.11)}
</svg>"""
        (ASSETS_DIR / "work" / fname).write_text(btn_xml)
        print(f"Generated {fname}")


# ==========================================
# 6. ENRICHED TECH STACK (6 PRIORITIZED PANELS)
# ==========================================
def generate_stack():
    w, h = 1000, 504
    # Exact 9 verified categories grounded in actual repository manifests & internships
    panels = [
        ("01 // PROGRAMMING LANGUAGES", [
            "PYTHON", "JAVA", "C", "TYPESCRIPT", "JAVASCRIPT",
            "SQL", "BASH / SHELL", "HTML5", "CSS3",
        ]),
        ("02 // AI / MACHINE LEARNING", [
            "PYTORCH", "SCIKIT-LEARN", "YOLO", "OPENCV",
            "RANDOM FOREST", "LINEAR REG.", "KNN", "DECISION TREES", "MODEL EVAL.",
        ]),
        ("03 // GENAI & RETRIEVAL", [
            "RAG", "FAISS", "EMBEDDINGS", "LANGCHAIN", "LANGGRAPH",
            "GEMINI API", "GROQ API", "AGENTIC FLOWS", "HUMAN-IN-LOOP",
        ]),
        ("04 // BACKEND & APIS", [
            "FASTAPI", "SPRING BOOT", "REST APIS", "SQLALCHEMY",
            "ALEMBIC", "PYDANTIC", "PYTEST", "API INTEGRATION", "VALIDATION",
        ]),
        ("05 // FRONTEND DEVELOPMENT", [
            "NEXT.JS", "REACT.JS", "TAILWIND CSS", "THREE.JS / R3F",
            "GSAP", "MOTION", "MAPLIBRE GL", "LEAFLET", "RESPONSIVE UI",
        ]),
        ("06 // DATABASES & ORMS", [
            "POSTGRESQL", "SQLITE", "SUPABASE", "MYSQL",
            "SQLALCHEMY ORM", "SCHEMA DESIGN", "MIGRATIONS", "DATA MODELLING",
        ]),
        ("07 // DATA & VISUALISATION", [
            "PANDAS", "NUMPY", "MATPLOTLIB", "TABLEAU",
            "HYPER API", "ECHARTS GL", "PLOTLY", "STREAMLIT", "DATA CLEANING",
        ]),
        ("08 // TOOLS & PLATFORMS", [
            "GIT & GITHUB", "DOCKER COMPOSE", "LINUX / KALI", "VS CODE",
            "JUPYTER", "VERCEL", "RENDER", "PLAYWRIGHT", "OVERLEAF",
        ]),
        ("09 // CORE COMPUTER SCIENCE", [
            "DSA", "OOP", "OS", "DBMS", "NETWORKS",
            "AUTOMATED TESTS", "NET. SECURITY", "CACHE / RIPES", "PROVENANCE",
        ]),
    ]

    col_w = 300
    row_h = 148
    x_gap = 20
    y_gap = 16
    start_x = 30
    start_y = 14

    panel_xml = ""
    for i, (title, items) in enumerate(panels):
        col = i % 3
        row = i // 3
        px = start_x + col * (col_w + x_gap)
        py = start_y + row * (row_h + y_gap)

        chip_xml = ""
        x = px + 14
        y = py + 44
        for it in items:
            tw = measure_text(FONT_INTER, it, 8, tracking=0.065) + 14
            if x + tw > px + col_w - 14:
                x = px + 14
                y += 27
            chip_xml += f"""
            <rect x="{x:.1f}" y="{y}" width="{tw:.1f}" height="21" rx="4" fill="{COLOR_GREY_CHIP}" stroke="{COLOR_BORDER}" stroke-width="0.8"/>
            {text_path(FONT_INTER, it, x + tw/2, y + 14, 8, fill=COLOR_WHITE, anchor="middle", tracking=0.065)}
            """
            x += tw + 5.5

        panel_xml += f"""
        <rect class="card-hover" x="{px}" y="{py}" width="{col_w}" height="{row_h}" rx="6" fill="{COLOR_CARD}" stroke="{COLOR_BORDER}" stroke-width="1"/>
        {text_path(FONT_INTER, title, px+14, py+26, 9, fill=COLOR_RED_HOT, tracking=0.12)}
        <line x1="{px+14}" y1="{py+34}" x2="{px+col_w-14}" y2="{py+34}" stroke="{COLOR_BORDER}" stroke-width="0.7"/>
        {chip_xml}
        """

    svg = svg_wrapper(w, h, panel_xml)
    (ASSETS_DIR / "stack" / "stack_grid.svg").write_text(svg)
    print("Generated stack_grid.svg with 9 evidence-verified categories")


# ==========================================
# 7. 3D ISOMETRIC SKYLINE (PERFECT CLEARANCE & ALIGNED MONTHS)
# ==========================================
def generate_skyline():
    w, h = 1000, 385

    manifest_path = REPO_ROOT / "scripts" / "manifest.json"
    with open(manifest_path) as f:
        manifest = json.load(f)

    days = manifest["days"]
    total_contributions = manifest["contributions"]
    current_streak = manifest["current_streak_days"]
    longest_streak = manifest["longest_streak_days"]

    header = f"""
    {text_path(FONT_INTER, "07 // GITHUB LIVING RECORD", 50, 38, 11, fill=COLOR_RED_HOT, tracking=0.15)}
    {text_path(FONT_ANTON, "AUTHENTIC 3D CONTRIBUTION SKYLINE", 50, 75, 32, fill=COLOR_WHITE, tracking=0.03)}
    {text_path(FONT_INTER, f"{total_contributions} CONTRIBUTIONS (NOV 2025 - NOV 2026) // SNAPSHOT", 50, 98, 10, fill=COLOR_GREY_MUTED, tracking=0.09)}
    
    <g transform="translate(680, 20)">
      <rect class="card-hover" x="0" y="0" width="270" height="74" rx="6" fill="{COLOR_CARD}" stroke="{COLOR_BORDER}" stroke-width="1"/>
      {text_path(FONT_INTER, "CURRENT STREAK", 20, 25, 9, fill=COLOR_GREY_MUTED, tracking=0.15)}
      {text_path(FONT_ANTON, f"{current_streak} DAYS", 20, 55, 26, fill=COLOR_RED_HOT, tracking=0.03)}
      {text_path(FONT_INTER, f"LONGEST: {longest_streak} DAYS", 130, 53, 10, fill=COLOR_WHITE, tracking=0.1)}
    </g>
    """

    x_start = 75
    col_w = 16.2
    tile_w = 7.5
    tile_h = 3.8

    pillars = []
    weeks_count = 52

    for week_idx in range(weeks_count):
        base_x = x_start + week_idx * col_w
        for day_idx in range(7):
            idx = week_idx * 7 + day_idx
            if idx >= len(days):
                continue
            count = days[idx]["count"]

            cx = base_x - (day_idx - 3) * 4.5
            cy = 230 + (day_idx - 3) * 8.0

            if count == 0:
                ht = 3
                top_col = "#151518"
                side_col = "#0D0D0F"
                side_col_r = "#08080A"
            elif count <= 2:
                ht = 14
                top_col = "#720000"
                side_col = "#450204"
                side_col_r = "#300102"
            elif count <= 5:
                ht = 26
                top_col = COLOR_RED_ACCENT
                side_col = "#650508"
                side_col_r = "#480305"
            elif count <= 9:
                ht = 42
                top_col = COLOR_RED_HOT
                side_col = COLOR_RED_ACCENT
                side_col_r = "#650508"
            else:
                ht = 58
                top_col = "#FF525D"
                side_col = COLOR_RED_HOT
                side_col_r = COLOR_RED_ACCENT

            top_p = f"{cx},{cy - tile_h - ht} {cx + tile_w},{cy - ht} {cx},{cy + tile_h - ht} {cx - tile_w},{cy - ht}"
            left_p = f"{cx - tile_w},{cy - ht} {cx},{cy + tile_h - ht} {cx},{cy + tile_h} {cx - tile_w},{cy}"
            right_p = f"{cx + tile_w},{cy - ht} {cx},{cy + tile_h - ht} {cx},{cy + tile_h} {cx + tile_w},{cy}"

            polygon_xml = f"""
            <polygon points="{left_p}" fill="{side_col}"/>
            <polygon points="{right_p}" fill="{side_col_r}"/>
            <polygon points="{top_p}" fill="{top_col}" stroke="{COLOR_BG}" stroke-width="0.5"/>
            """
            sort_order = day_idx * 100 + week_idx
            pillars.append((sort_order, polygon_xml))

    pillars.sort(key=lambda p: p[0])
    rendered_pillars = "\n".join([p[1] for p in pillars])

    landmark_months = [
        ("NOV '25", 0), ("DEC", 4), ("JAN '26", 8), ("FEB", 12), ("MAR", 17),
        ("APR", 21), ("MAY", 25), ("JUN", 30), ("JUL", 34), ("AUG", 38),
        ("SEP", 43), ("OCT", 47), ("NOV '26", 51)
    ]

    months_xml = ""
    for name, wk in landmark_months:
        mx = x_start + wk * col_w
        months_xml += f"""
        <line x1="{mx:.1f}" y1="298" x2="{mx:.1f}" y2="306" stroke="{COLOR_BORDER}" stroke-width="1"/>
        {text_path(FONT_INTER, name, mx, 325, 9, fill=COLOR_GREY_MUTED, anchor="middle", tracking=0.15)}
        """

    inner = f"""
    {header}
    <g>
      {rendered_pillars}
    </g>
    <line x1="60" y1="298" x2="940" y2="298" stroke="{COLOR_BORDER}" stroke-width="0.8"/>
    {months_xml}
    """
    svg = svg_wrapper(w, h, inner)
    (ASSETS_DIR / "activity" / "skyline_3d.svg").write_text(svg)
    print("Generated skyline_3d.svg with zero overlaps and aligned months")


# ==========================================
# 8. WINS & HONOURS (100% VISUAL CARDS)
# ==========================================
def generate_wins():
    w, h = 1000, 560

    # Academic Excellence Bar (integrated cleanly, not a school marksheet)
    acad_bar = f"""
    <rect class="card-hover" x="30" y="12" width="940" height="62" rx="6" fill="{COLOR_CARD}" stroke="{COLOR_BORDER}" stroke-width="1"/>
    {text_path(FONT_INTER, "ACADEMIC EXCELLENCE", 50, 34, 8.5, fill=COLOR_RED_HOT, tracking=0.14)}
    {text_path(FONT_ANTON, "10.00 / 10.00 CGPA", 50, 59, 20, fill=COLOR_WHITE, tracking=0.02)}
    <line x1="275" y1="24" x2="275" y2="62" stroke="{COLOR_BORDER}" stroke-width="1"/>
    {text_path(FONT_INTER, "SEMESTER CONSISTENCY", 295, 34, 8.5, fill=COLOR_GREY_MUTED, tracking=0.12)}
    {text_path(FONT_ANTON, "4X 10.00 SGPA", 295, 59, 20, fill=COLOR_RED_HOT, tracking=0.02)}
    <line x1="485" y1="24" x2="485" y2="62" stroke="{COLOR_BORDER}" stroke-width="1"/>
    {text_path(FONT_INTER, "CLASS XII // SENIOR SECONDARY", 505, 34, 8.5, fill=COLOR_GREY_MUTED, tracking=0.1)}
    {text_path(FONT_ANTON, "96.8%", 505, 59, 20, fill=COLOR_WHITE, tracking=0.02)}
    <line x1="725" y1="24" x2="725" y2="62" stroke="{COLOR_BORDER}" stroke-width="1"/>
    {text_path(FONT_INTER, "CLASS X // SECONDARY", 745, 34, 8.5, fill=COLOR_GREY_MUTED, tracking=0.1)}
    {text_path(FONT_ANTON, "96.6%", 745, 59, 20, fill=COLOR_WHITE, tracking=0.02)}
    """

    wins = [
        ("FIRST RUNNER-UP", "PFRDA INNOVATE4NPS // IIT KANPUR", "2026", "NPS Saathi — backend RAG & pension analytics prototype.", COLOR_RED_HOT),
        ("FIRST PRIZE // SAHAI", "DESIGN FOR HER // IEEE GEC BARTON HILL", "2026", "Idea pitching competition winner (concept, not clinically deployed).", COLOR_WHITE),
        ("FIRST PRIZE // ROADSENSE AI", "SEMESTER 5 CSE PROJECT EXPO", "2026", "Top project award for road-damage detection & prioritization.", COLOR_RED_HOT),
        ("THIRD PRIZE // SILENCE INDEX", "ART//CODE VIRTUAL HACKATHON", "2026", "Team of 2 — heritage omission auditing & spatial cartography.", COLOR_WHITE),
        ("PATENT APPLICATION FILED", "INDIAN PATENT // APP NO. 202641048328", "APR 2026", "Guardian Wing fleet intelligence (application filed, not granted).", COLOR_WHITE),
        ("BEST PERFORMER AWARD", "GEC THRISSUR AI & ML INTERNSHIP", "JUN 2026", "Recognized for applied AI & ML summer internship performance.", COLOR_WHITE),
        ("SELECTED // PRE-INCUBATION", "KSUM SHE BUILDS & SBT 3.0", "2026", "Selected for KSUM She Builds Hackathon & She Builds Tech 3.0.", COLOR_WHITE),
        ("SHORTLISTED // YIP & SIH", "K-DISC YIP 2026 // SIH 2025 & 2026", "2025-26", "YIP 2026 shortlist; SIH internal round selected (2025 & 2026).", COLOR_WHITE),
    ]

    tiles = ""
    for i, (title, org, date, blurb, accent) in enumerate(wins):
        col = i % 2
        row = i // 2
        x = 30 + col * 480
        y = 88 + row * 94

        tiles += f"""
        <g transform="translate({x}, {y})">
          <rect class="card-hover" x="0" y="0" width="460" height="82" rx="6" fill="{COLOR_CARD}" stroke="{COLOR_BORDER}" stroke-width="1"/>
          {text_path(FONT_INTER, f"{org} // {date}", 18, 22, 8.5, fill=COLOR_GREY_MUTED, tracking=0.09)}
          {text_path(FONT_ANTON, title, 18, 46, 18.5, fill=accent, tracking=0.025)}
          {render_wrapped_text(FONT_INTER, blurb, 18, 66, 8.8, max_width=424, line_height=11.5, fill=COLOR_GREY_MUTED, tracking=0.02, max_lines=1)}
        </g>
        """

    # Additional recognition row (4 compact cards)
    extras = [
        ("3RD PRIZE", "BUSINESS PLAN // AURACARE", "Commercial viability pitch"),
        ("2ND PRIZE", "TECH TRIVIA // BEACHHACK S6", "Side-event quiz award"),
        ("1ST // 2ND", "SYNAPSE // ARGUMENT ARENA", "Parliamentary & Oxford debate"),
        ("3RD // TOP 10", "MICRO PRES. // FORTRESS OF FACTS", "Communication & quiz honors"),
    ]
    extra_xml = ""
    for i, (rank, name, sub) in enumerate(extras):
        x = 30 + i * 240
        extra_xml += f"""
        <g transform="translate({x}, 472)">
          <rect class="card-hover" x="0" y="0" width="220" height="74" rx="6" fill="{COLOR_CARD}" stroke="{COLOR_BORDER}" stroke-width="1"/>
          {text_path(FONT_ANTON, rank, 14, 29, 17, fill=COLOR_RED_HOT, tracking=0.02)}
          {text_path(FONT_INTER, name, 14, 47, 7.6, fill=COLOR_WHITE, tracking=0.05)}
          {text_path(FONT_INTER, sub, 14, 62, 7.8, fill=COLOR_GREY_MUTED, tracking=0.02)}
        </g>
        """

    svg = svg_wrapper(w, h, acad_bar + tiles + extra_xml)
    (ASSETS_DIR / "wins" / "wins_wall.svg").write_text(svg)
    print("Generated wins_wall.svg with academic bar, 8 major wins & 4 additional recognitions")


# ==========================================
# 9. EVENTS COORDINATED (PROFESSIONAL CARDS)
# ==========================================
def generate_events():
    w, h = 1000, 240
    events = [
        ("IMMERSIVEA '26", "MAIN COORDINATOR // VR SIMULATION", "Led planning, setup & coordination for 100+ participants. Received wide appreciation."),
        ("TECH BINGO", "COORDINATOR // TECHLETICS '26", "Managed 100+ internal & external participants across interactive technical rounds."),
        ("VIDGENESIS", "EVENT COORDINATOR // DIGITAL MEDIA", "Coordinated evaluation rubrics, submissions & judging for 30+ student creators."),
        ("POSH ACT TALK", "SESSION COORDINATOR", "Managed logistics, speaker coordination & engagement for awareness symposium."),
    ]

    cards = ""
    for i, (title, role, desc) in enumerate(events):
        col = i % 2
        row = i // 2
        x = 30 + col * 480
        y = 14 + row * 108

        cards += f"""
        <g transform="translate({x}, {y})">
          <rect class="card-hover" x="0" y="0" width="460" height="96" rx="6" fill="{COLOR_CARD}" stroke="{COLOR_BORDER}" stroke-width="1"/>
          {text_path(FONT_INTER, role, 20, 23, 9, fill=COLOR_RED_HOT, tracking=0.11)}
          {text_path(FONT_ANTON, title, 20, 49, 20, fill=COLOR_WHITE, tracking=0.03)}
          {render_wrapped_text(FONT_INTER, desc, 20, 68, 9, max_width=420, line_height=12.5, fill=COLOR_GREY_MUTED, tracking=0.02, max_lines=2)}
        </g>
        """

    svg = svg_wrapper(w, h, cards)
    (ASSETS_DIR / "events" / "events_cards.svg").write_text(svg)
    print("Generated events_cards.svg with wrapped text")


# ==========================================
# 10. HACKATHONS & IDEATHONS (CARD SHOWCASE)
# ==========================================
def generate_hackathons():
    w, h = 1000, 212
    panels = [
        ("01 // HACKATHONS PARTICIPATED", "PFRDA (IIT KANPUR) * SMART INDIA HACKATHON * ISRO BHARATIYA ANTARIKSH * MAKE-A-TON (ODOO x CUSAT) * BUILD WITH AI * HACK@HOME * TINK-HER-HACK * ART//CODE * HACK FOR CHRIST * ONDC HACKATHON * AGENTIC AI (ZIRODIGITAL) * HACKNOWA GLOBAL 2026 * GAVS HACKATHON", 30, 14, 460, 184),
        ("02 // IDEATHONS & CONFERENCES", "DESIGN FOR HER (GEC BARTON HILL) * SYNERGIES (IES) * PITCH PERFECT (CCE) * INCEPTION (CCE) * YOUNG INNOVATORS PROGRAMME (K-DISC) * SPACEUP UNCONFERENCE (CUSAT) * SUSTAINX CONFERENCE (IGBC & CUSAT) * YESS SUMMIT (NIT CALICUT) * UST GENCYS CONFERENCE", 510, 14, 460, 184),
    ]

    panel_xml = ""
    for title, text_items, px, py, pw, ph in panels:
        # Split items by * and render chips
        items = [x.strip() for x in text_items.split("*")]
        chip_xml = ""
        x = px + 18
        y = py + 48
        for it in items:
            tw = measure_text(FONT_INTER, it, 8.5, tracking=0.08) + 16
            if x + tw > px + pw - 18:
                x = px + 18
                y += 28
            chip_xml += f"""
            <rect x="{x}" y="{y}" width="{tw}" height="22" rx="4" fill="{COLOR_GREY_CHIP}" stroke="{COLOR_BORDER}" stroke-width="0.8"/>
            {text_path(FONT_INTER, it, x+8, y+15, 8.5, fill=COLOR_WHITE, tracking=0.08)}
            """
            x += tw + 6

        panel_xml += f"""
        <rect class="card-hover" x="{px}" y="{py}" width="{pw}" height="{ph}" rx="6" fill="{COLOR_CARD}" stroke="{COLOR_BORDER}" stroke-width="1"/>
        {text_path(FONT_INTER, title, px+20, py+30, 10, fill=COLOR_RED_HOT, tracking=0.15)}
        {chip_xml}
        """

    svg = svg_wrapper(w, h, panel_xml)
    (ASSETS_DIR / "hackathons" / "hackathons_cards.svg").write_text(svg)
    print("Generated hackathons_cards.svg")


# ==========================================
# 11. INTERNSHIP TIMELINE (FLOWCHART ONLY)
# ==========================================
def generate_timeline():
    w, h = 1000, 278
    stages = [
        ("INT // 01", "INFOSYS 6.0", "Springboard Virtual", "AI / ML Internship", "FitPlan.ai Capstone"),
        ("INT // 02", "INFOSYS 7.0", "Springboard Virtual", "Data Visualization", "Aegis.dv (22 Tests)"),
        ("INT // 03", "GEC THRISSUR", "Summer Internship", "Applied AI / ML", "Best Performer '26"),
        ("TRG // 04", "VOIS / VIF", "Edunet x AICTE", "Cybersecurity Prog.", "Keylogger Study"),
        ("TRG // 05", "IBM SKILLSBUILD", "Edunet x AICTE", "Frontend / Web Prog.", "Quiz Application"),
        ("TRG // 06", "SHELL", "Edunet x AICTE", "AI / ML Programme", "MODIS Detection"),
        ("TRG // 07", "IBM SKILLSBUILD", "Edunet x AICTE", "AI / ML Programme", "Salary Predictor"),
    ]

    step_w = 132
    start_x = 38
    box_w = 122
    box_h = 160
    cards = ""

    for i, (num, partner, org, domain, project) in enumerate(stages):
        x = start_x + i * step_w
        badge_col = COLOR_RED_HOT if num.startswith("INT") else COLOR_GREY_MUTED
        cards += f"""
        <g transform="translate({x}, 32)">
          <circle cx="{box_w/2}" cy="30" r="5" fill="{badge_col}"/>
          <circle cx="{box_w/2}" cy="30" r="11" fill="none" stroke="{COLOR_BORDER}" stroke-width="1"/>
          
          <rect class="card-hover" x="0" y="55" width="{box_w}" height="{box_h}" rx="6" fill="{COLOR_CARD}" stroke="{COLOR_BORDER}" stroke-width="1"/>
          {text_path(FONT_INTER, num, 12, 76, 8.2, fill=badge_col, tracking=0.12)}
          {text_path(FONT_ANTON, partner, 12, 101, 14.5, fill=COLOR_WHITE, tracking=0.02)}
          {text_path(FONT_INTER, org, 12, 121, 7.6, fill=COLOR_GREY_MUTED, tracking=0.02)}
          {text_path(FONT_INTER, domain, 12, 139, 7.8, fill=COLOR_RED_ACCENT, tracking=0.02)}
          <line x1="12" y1="156" x2="{box_w - 12}" y2="156" stroke="{COLOR_BORDER}" stroke-width="1"/>
          {text_path(FONT_INTER, project, 12, 182, 7.8, fill=COLOR_WHITE, tracking=0.02)}
        </g>
        """

    legend = f"""
    <circle cx="48" cy="24" r="4" fill="{COLOR_RED_HOT}"/>
    {text_path(FONT_INTER, "INT = STRUCTURED INTERNSHIP", 58, 27.5, 8.2, fill=COLOR_GREY_MUTED, tracking=0.09)}
    <circle cx="255" cy="24" r="4" fill="{COLOR_GREY_MUTED}"/>
    {text_path(FONT_INTER, "TRG = SHORT TRAINING / EDUNET-AICTE PROGRAMME", 265, 27.5, 8.2, fill=COLOR_GREY_MUTED, tracking=0.09)}
    """

    inner = f"""
    {legend}
    <line x1="50" y1="62" x2="950" y2="62" stroke="{COLOR_BORDER_HOT}" stroke-width="1.5"/>
    {cards}
    """
    svg = svg_wrapper(w, h, inner)
    (ASSETS_DIR / "timeline" / "internships_timeline.svg").write_text(svg)
    print("Generated internships_timeline.svg distinguishing internships vs training programmes")


# ==========================================
# 12. OFF-DUTY BENTO (WITH BOBBY THE CAT)
# ==========================================
def generate_offduty():
    w, h = 1000, 212
    fav_title = 'FAVOURITE: "NEVER LIE"'
    inner = f"""
    <rect class="card-hover" x="30" y="16" width="220" height="180" rx="6" fill="{COLOR_CARD}" stroke="{COLOR_BORDER}" stroke-width="1"/>
    {text_path(FONT_INTER, "12 // PET COMPANION", 45, 44, 9.5, fill=COLOR_RED_HOT, tracking=0.13)}
    {text_path(FONT_ANTON, "BOBBY THE CAT", 45, 81, 22, fill=COLOR_WHITE, tracking=0.03)}
    {text_path(FONT_INTER, "FELINE CHIEF AUDITOR", 45, 106, 9.5, fill=COLOR_RED_HOT, tracking=0.08)}
    <line x1="45" y1="122" x2="235" y2="122" stroke="{COLOR_BORDER}" stroke-width="1"/>
    {render_wrapped_text(FONT_INTER, "Dedicated pet lover & proud cat parent.", 45, 146, 9, max_width=190, line_height=12.5, fill=COLOR_GREY_MUTED, tracking=0.03, max_lines=2)}

    <rect class="card-hover" x="270" y="16" width="220" height="180" rx="6" fill="{COLOR_CARD}" stroke="{COLOR_BORDER}" stroke-width="1"/>
    {text_path(FONT_INTER, "12 // READING LIST", 285, 44, 9.5, fill=COLOR_RED_HOT, tracking=0.13)}
    {text_path(FONT_ANTON, "FREIDA MCFADDEN", 285, 81, 21, fill=COLOR_WHITE, tracking=0.03)}
    {text_path(FONT_INTER, fav_title, 285, 106, 9.5, fill=COLOR_RED_HOT, tracking=0.08)}
    <line x1="285" y1="122" x2="475" y2="122" stroke="{COLOR_BORDER}" stroke-width="1"/>
    {render_wrapped_text(FONT_INTER, "Psychological thrillers & puzzle mysteries.", 285, 146, 9, max_width=190, line_height=12.5, fill=COLOR_GREY_MUTED, tracking=0.03, max_lines=2)}

    <rect class="card-hover" x="510" y="16" width="220" height="180" rx="6" fill="{COLOR_CARD}" stroke="{COLOR_BORDER}" stroke-width="1"/>
    {text_path(FONT_INTER, "12 // RHETORIC", 525, 44, 9.5, fill=COLOR_RED_HOT, tracking=0.13)}
    {text_path(FONT_ANTON, "DEBATE & ORATORY", 525, 81, 21, fill=COLOR_WHITE, tracking=0.03)}
    {text_path(FONT_INTER, "SYNAPSE CHAMPION", 525, 106, 9.5, fill=COLOR_WHITE, tracking=0.08)}
    <line x1="525" y1="122" x2="715" y2="122" stroke="{COLOR_BORDER}" stroke-width="1"/>
    {render_wrapped_text(FONT_INTER, "Parliamentary debate & competitive rhetoric.", 525, 146, 9, max_width=190, line_height=12.5, fill=COLOR_GREY_MUTED, tracking=0.03, max_lines=2)}

    <rect class="card-hover" x="750" y="16" width="220" height="180" rx="6" fill="{COLOR_CARD}" stroke="{COLOR_BORDER}" stroke-width="1"/>
    {text_path(FONT_INTER, "12 // ECOSYSTEM", 765, 44, 9.5, fill=COLOR_RED_HOT, tracking=0.13)}
    {text_path(FONT_ANTON, "COMMUNITY LEAD", 765, 81, 21, fill=COLOR_WHITE, tracking=0.03)}
    {text_path(FONT_INTER, "TINKERHUB // FOSS", 765, 106, 9.5, fill=COLOR_RED_HOT, tracking=0.08)}
    <line x1="765" y1="122" x2="955" y2="122" stroke="{COLOR_BORDER}" stroke-width="1"/>
    {render_wrapped_text(FONT_INTER, "Hackathons, peer learning & mentorship.", 765, 146, 9, max_width=190, line_height=12.5, fill=COLOR_GREY_MUTED, tracking=0.03, max_lines=2)}
    """
    svg = svg_wrapper(w, h, inner)
    (ASSETS_DIR / "offduty" / "offduty_bento.svg").write_text(svg)
    print("Generated offduty_bento.svg")


# ==========================================
# 13. CLOSING SECTION & BUTTONS
# ==========================================
def generate_closing_and_buttons():
    w, h = 1000, 240
    t_lets = text_path(FONT_ANTON, "LET'S BUILD", 50, 115, 70, fill="none", stroke=COLOR_WHITE, stroke_width=2.0, tracking=0.03)
    t_together = text_path(FONT_ANTON, "SOMETHING REAL.", 50, 192, 70, fill=COLOR_RED_HOT, tracking=0.03)
    inner = f"""
    {text_path(FONT_INTER, "13 // DIRECT COLLABORATIONS", 50, 35, 11, fill=COLOR_RED_HOT, tracking=0.15)}
    {t_lets}
    {t_together}
    """
    (ASSETS_DIR / "closing" / "closing_hero.svg").write_text(svg_wrapper(w, h, inner))
    print("Generated closing_hero.svg with generous vertical line clearance")

    buttons = [
        ("btn_resume.svg", "RESUME (PDF)", 160, COLOR_BORDER_HOT, COLOR_RED_HOT),
        ("btn_linkedin.svg", "LINKEDIN", 135, COLOR_BORDER, COLOR_WHITE),
        ("btn_github.svg", "GITHUB", 125, COLOR_BORDER, COLOR_WHITE),
        ("btn_leetcode.svg", "LEETCODE", 135, COLOR_BORDER, COLOR_WHITE),
        ("btn_goodreads.svg", "GOODREADS", 145, COLOR_BORDER, COLOR_WHITE),
        ("btn_email.svg", "EMAIL", 120, COLOR_BORDER, COLOR_WHITE),
    ]

    for filename, label, bw, border_col, txt_col in buttons:
        bh = 44
        btn_xml = f"""
        <rect class="card-hover" x="2" y="2" width="{bw-4}" height="{bh-4}" rx="20" fill="{COLOR_CARD}" stroke="{border_col}" stroke-width="1.5"/>
        {text_path(FONT_INTER, label, bw/2, 27, 11, fill=txt_col, anchor="middle", tracking=0.15)}
        """
        btn_svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {bw} {bh}" width="{bw}" height="{bh}">
  <defs>
    <style>
      .card-hover {{
        transition: all 0.25s ease;
        cursor: pointer;
      }}
      .card-hover:hover {{
        stroke: {COLOR_RED_HOT} !important;
        stroke-width: 2px !important;
        filter: drop-shadow(0 0 10px rgba(226, 35, 47, 0.6));
      }}
    </style>
  </defs>
  <rect width="100%" height="100%" fill="{COLOR_BG}"/>
  {btn_xml}
</svg>"""
        (ASSETS_DIR / "closing" / filename).write_text(btn_svg)
        print(f"Generated {filename}")


if __name__ == "__main__":
    generate_hero()
    generate_marquee()
    generate_about()
    generate_numbers()
    generate_organizations()
    generate_clubs()
    generate_all_project_cards()
    generate_stack()
    generate_skyline()
    generate_wins()
    generate_events()
    generate_hackathons()
    generate_timeline()
    generate_offduty()
    generate_closing_and_buttons()
    print("All SVGs successfully generated!")
