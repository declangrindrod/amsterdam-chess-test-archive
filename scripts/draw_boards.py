"""Draw the HD boards in subtests/*/hd/ from the positions in data/.

Every board is drawn with python-chess in the ACT's own colours (light squares
#ccffff, dark squares #33ccff) with board coordinates, as an SVG, then
rendered to PNG with CairoSVG (2000 px boards; recall answer screens at
2936 x 1560 px).

Usage:
    python scripts/draw_boards.py           # redraw every image
    python scripts/draw_boards.py --check   # redraw in memory and compare with
                                            # the images in the repository

With python-chess 1.11.2 and CairoSVG 2.9.1 the SVGs come out byte for byte
identical to the ones in the repository and the PNGs pixel for pixel
identical. Requires the packages in scripts/requirements.txt.
"""
import csv
import io
import sys
from pathlib import Path

import cairosvg
import chess
import chess.svg
from PIL import Image, ImageChops

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
COLOURS = {"square light": "#ccffff", "square dark": "#33ccff", "coord": "#333333", "margin": "#ffffff"}
BOARD_PX = 2000
SCREEN_PX = 2936  # recall answer screen: twice its 1468 px SVG width
PIECE_ORDER = (chess.KING, chess.QUEEN, chess.ROOK, chess.BISHOP, chess.KNIGHT, chess.PAWN)


def read_csv(name):
    with open(DATA / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def board_svg(board, lastmove=None, arrows=(), size=800):
    return chess.svg.board(board, coordinates=True, colors=COLOURS, size=size, lastmove=lastmove, arrows=list(arrows))


def probe_arrow(square):
    """python-chess draws an arrow from a square to itself as a circle on that square."""
    sq = chess.parse_square(square)
    return chess.svg.Arrow(sq, sq, color="#000000")


def answer_screen_svg(square):
    """The blank probe board with the 12 piece types and an Empty box to its right.

    This screen is a reconstruction: no image of the original answer screen survives.
    """
    board = board_svg(chess.BaseBoard.empty(), arrows=[probe_arrow(square)], size=None)
    board = board.replace(board[:board.index(">") + 1], '<svg x="0" y="0" width="390" height="390" viewBox="0 0 390 390">', 1)
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
             'viewBox="0 0 734 390" width="1468" height="780"><rect width="734" height="390" fill="#ffffff"/>', board]
    for colour, y in ((chess.BLACK, 114), (chess.WHITE, 164)):
        for k, piece_type in enumerate(PIECE_ORDER):
            x = 420 + 50 * k
            parts.append(f'<rect x="{x}" y="{y}" width="44" height="44" fill="#ccffff" stroke="#333333" stroke-width="1"/>')
            parts.append(chess.svg.piece(chess.Piece(piece_type, colour), size=44).replace("<svg ", f'<svg x="{x}" y="{y}" ', 1))
    parts.append('<rect x="520" y="232" width="94" height="44" fill="#ccffff" stroke="#333333" stroke-width="1"/>')
    parts.append('<text x="567.0" y="260.0" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" '
                 'font-size="17" fill="#222222">Empty</text>')
    parts.append("</svg>")
    return "\n".join(parts)


def all_images():
    """Yield (path without extension, svg text, png width) for every HD image."""
    for r in read_csv("choose_a_move_items.csv"):
        yield ROOT / r["hd_image"][:-4], board_svg(chess.Board(r["fen"])), BOARD_PX

    for r in read_csv("recall_items.csv"):
        base = ROOT / r["hd_image"][: -len("_position.svg")]
        yield Path(f"{base}_position"), board_svg(chess.Board(r["fen"])), BOARD_PX
        yield Path(f"{base}_probe_board"), board_svg(chess.BaseBoard.empty(), arrows=[probe_arrow(r["probe_square"])]), BOARD_PX
        yield Path(f"{base}_answer_screen"), answer_screen_svg(r["probe_square"]), SCREEN_PX

    hd = ROOT / "subtests" / "3_predict_a_move" / "hd"
    for r in read_csv("predict_a_move_items.csv"):
        name = f"P{int(r['item']):02d}"
        board = chess.Board(r["fen"])
        yield hd / f"{name}_item", board_svg(board), BOARD_PX
        for who, san in (("Liss", r["liss_move"]), ("Hector", r["hector_reply"])):
            if not san:  # Black resigned after White's 42nd move
                continue
            move = board.parse_san(san)
            board.push(move)
            yield hd / f"{name}_after_{who}_{san.rstrip('+#')}", board_svg(board, lastmove=move), BOARD_PX


def render_png(svg, width):
    return cairosvg.svg2png(bytestring=svg.encode(), output_width=width)


def main(check):
    n = differ = 0
    for base, svg, width in all_images():
        n += 1
        svg_path, png_path = base.with_suffix(".svg"), base.with_suffix(".png")
        png = render_png(svg, width)
        if check:
            same_svg = svg_path.exists() and svg_path.read_text() == svg
            same_png = png_path.exists() and ImageChops.difference(
                Image.open(png_path).convert("RGBA"), Image.open(io.BytesIO(png)).convert("RGBA")).getbbox() is None
            if not (same_svg and same_png):
                differ += 1
                print(f"differs: {base.relative_to(ROOT)} (svg {'same' if same_svg else 'different'}, png {'same' if same_png else 'different'})")
        else:
            svg_path.write_text(svg)
            png_path.write_bytes(png)
    print(f"{n} images {'checked' if check else 'drawn'}" + (f", {differ} differ" if check else ""))
    return differ


if __name__ == "__main__":
    sys.exit(1 if main("--check" in sys.argv) else 0)
