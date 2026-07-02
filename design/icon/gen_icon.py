#!/usr/bin/env python3
"""Generate the Hubby patchwork-H app icon as SVG (+ render helpers)."""

# palette
GREEN="#33463C"; PLUM="#8E566A"; OAK="#C49A6C"; HONEY="#D9A441"
SAGE="#8FA894"; TERRA="#B4472F"; WALNUT="#5E3F28"; CREAM="#FAF6EC"
BEIGE="#EFE6D4"; PLUML="#CE9DAC"; INK="#161B17"

# --- pattern tile builders (return inner svg for one <pattern> of given size) ---
def p_stripe(bg,fg,rot=45):
    return (f'<pattern id="{{id}}" width="26" height="26" patternUnits="userSpaceOnUse" '
            f'patternTransform="rotate({rot})"><rect width="26" height="26" fill="{bg}"/>'
            f'<rect width="13" height="26" fill="{fg}"/></pattern>')
def p_vline(bg,fg):
    return (f'<pattern id="{{id}}" width="22" height="22" patternUnits="userSpaceOnUse">'
            f'<rect width="22" height="22" fill="{bg}"/>'
            f'<rect width="8" height="22" fill="{fg}"/></pattern>')
def p_dot(bg,fg):
    return (f'<pattern id="{{id}}" width="34" height="34" patternUnits="userSpaceOnUse">'
            f'<rect width="34" height="34" fill="{bg}"/>'
            f'<circle cx="9" cy="9" r="6" fill="{fg}"/>'
            f'<circle cx="26" cy="26" r="6" fill="{fg}"/></pattern>')
def p_cross(bg,fg):
    return (f'<pattern id="{{id}}" width="24" height="24" patternUnits="userSpaceOnUse">'
            f'<rect width="24" height="24" fill="{bg}"/>'
            f'<rect width="24" height="5" y="9" fill="{fg}"/>'
            f'<rect width="5" height="24" x="9" fill="{fg}"/></pattern>')
def p_check(bg,fg):
    return (f'<pattern id="{{id}}" width="34" height="34" patternUnits="userSpaceOnUse">'
            f'<rect width="34" height="34" fill="{bg}"/>'
            f'<rect width="17" height="17" fill="{fg}"/>'
            f'<rect width="17" height="17" x="17" y="17" fill="{fg}"/></pattern>')
def p_plaid(bg,fg):
    return (f'<pattern id="{{id}}" width="40" height="40" patternUnits="userSpaceOnUse">'
            f'<rect width="40" height="40" fill="{bg}"/>'
            f'<rect width="40" height="12" y="6" fill="{fg}" opacity="0.55"/>'
            f'<rect width="12" height="40" x="6" fill="{fg}" opacity="0.55"/>'
            f'<rect width="40" height="4" y="26" fill="{fg}"/>'
            f'<rect width="4" height="40" x="26" fill="{fg}"/></pattern>')
def p_chevron(bg,fg):
    return (f'<pattern id="{{id}}" width="28" height="16" patternUnits="userSpaceOnUse">'
            f'<rect width="28" height="16" fill="{bg}"/>'
            f'<path d="M0,14 L14,2 L28,14" fill="none" stroke="{fg}" stroke-width="5"/></pattern>')
def p_herring(bg,fg):
    return (f'<pattern id="{{id}}" width="24" height="24" patternUnits="userSpaceOnUse">'
            f'<rect width="24" height="24" fill="{bg}"/>'
            f'<path d="M0,0 L12,12 M12,12 L24,0 M0,24 L12,12 M12,12 L24,24" '
            f'fill="none" stroke="{fg}" stroke-width="4"/></pattern>')

# H layout on a 5x5 grid; (col,row, builder, bg, fg)
PATCHES = [
    (0,0, p_stripe,  GREEN, HONEY),
    (0,1, p_dot,     OAK,   CREAM),
    (0,2, p_herring, PLUM,  CREAM),
    (0,3, p_cross,   SAGE,  GREEN),
    (0,4, p_chevron, TERRA, HONEY),
    (4,0, p_plaid,   PLUM,  BEIGE),
    (4,1, p_vline,   SAGE,  WALNUT),
    (4,2, p_chevron, HONEY, TERRA),
    (4,3, p_dot,     OAK,   GREEN),
    (4,4, p_check,   GREEN, OAK),
    (1,2, p_stripe,  TERRA, CREAM),
    (2,2, p_plaid,   CREAM, PLUM),
    (3,2, p_dot,     WALNUT,HONEY),
]

def build(bg_color, frame=True):
    SZ=1024; CELL=150; N=5
    span=CELL*N; margin=(SZ-span)//2
    defs=[]; cells=[]; stitches=[]
    for i,(c,r,fn,bg,fg) in enumerate(PATCHES):
        pid=f"pat{i}"
        defs.append(fn(bg,fg).replace("{id}",pid))
        x=margin+c*CELL; y=margin+r*CELL
        # fabric patch with a walnut seam edge, slightly rounded
        cells.append(
            f'<rect x="{x}" y="{y}" width="{CELL}" height="{CELL}" rx="10" '
            f'fill="url(#{pid})" stroke="{WALNUT}" stroke-width="4"/>')
        # running-stitch topstitch, inset from the seam
        ins=16
        stitches.append(
            f'<rect x="{x+ins}" y="{y+ins}" width="{CELL-2*ins}" height="{CELL-2*ins}" rx="8" '
            f'fill="none" stroke="{CREAM}" stroke-width="5" stroke-linecap="round" '
            f'stroke-dasharray="2 15"/>')
        stitches.append(
            f'<rect x="{x+ins}" y="{y+ins}" width="{CELL-2*ins}" height="{CELL-2*ins}" rx="8" '
            f'fill="none" stroke="{WALNUT}" stroke-width="5" stroke-linecap="round" '
            f'stroke-dasharray="2 15" stroke-dashoffset="1" opacity="0.35" transform="translate(1.5,1.5)"/>')

    frame_svg=""
    if frame:
        frame_svg=(f'<rect x="26" y="26" width="{SZ-52}" height="{SZ-52}" rx="188" fill="none" '
                   f'stroke="{HONEY}" stroke-width="10" opacity="0.9"/>'
                   f'<rect x="40" y="40" width="{SZ-80}" height="{SZ-80}" rx="176" fill="none" '
                   f'stroke="{WALNUT}" stroke-width="14" opacity="0.9"/>')

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {SZ} {SZ}" width="{SZ}" height="{SZ}">
<defs>{''.join(defs)}</defs>
<rect width="{SZ}" height="{SZ}" rx="220" fill="{bg_color}"/>
{frame_svg}
<g>{''.join(cells)}</g>
<g>{''.join(stitches)}</g>
</svg>'''

if __name__=="__main__":
    variants={
        "icon-green.svg": (GREEN,True),
        "icon-cream.svg": (BEIGE,True),
        "icon-ink.svg":   (INK,True),
    }
    for name,(bg,fr) in variants.items():
        with open(f"/home/ubuntu/{name}","w") as f:
            f.write(build(bg,fr))
        print("wrote",name)
