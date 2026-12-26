/* B2, chapter 9: the end of ornithine grows by one C and two N, and then urea is cut off. See figure.yaml. */
chbFigure("where-each-n-comes-from", (function () {

  var W = 460, H = 270, INK = "#334155", TEAL = "#0E7490", RED = "#B91C1C", BROWN = "#B45309";

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function bond(x1, y1, x2, y2, two) {
    var d = Math.hypot(x2 - x1, y2 - y1), nx = 2.6 * (y1 - y2) / d, ny = 2.6 * (x2 - x1) / d, out = "";
    (two ? [-1, 1] : [0]).forEach(function (k) {
      out += '<path stroke-width="1.7" ' + ink("stroke", INK) + ' d="M' + (x1 + k * nx).toFixed(1) + " " + (y1 + k * ny).toFixed(1) + "L" + (x2 + k * nx).toFixed(1) + " " + (y2 + k * ny).toFixed(1) + '"/>';
    });
    return out;
  }
  function disc(x, y, hex) { return '<circle fill="' + hex + '" fill-opacity="0.25" cx="' + x + '" cy="' + y + '" r="19"/>'; }
  var SAY = ["start", "parcel", "over", "second", "tear", "cut"], N = [0, 0, 1, 2, 2, 0], C = [0, 0, 1, 1, 1, 0], PAID = [0, 2, 2, 4, 4, 4];
  var NAMES = ["ornithine", "ornithine", "citrulline", "argininosuccinate", "arginine", "ornithine"];
  var X = 200, Y = 120, NH2 = "NH\u2082", PLUS = "\u207a";

  function group(x, y, hex, s) { return disc(x, y, hex) + text("lab", x + 1, y + 5, s); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { var s = Math.round(v.step); return { nitrogen: N[s], carbon: C[s], paid: PAID[s], say: SAY[s] }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", s = Math.round(v.step), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i;
      out.push(text("lab", 110, 34, NAMES[s]));
      // the end of the molecule: R, its own N, and what hangs on it
      out.push(text("lab", 40, Y + 5, "R"), bond(50, Y, 88, Y));
      if (s < 2 || s === 5) out.push(text("lab", 108, Y + 5, "NH\u2083" + PLUS));
      else {
        out.push(text("lab", 104, Y + 5, "NH"), bond(120, Y, X, Y), bond(X, Y, X, Y + 46, s > 2));
        out.push(group(X, Y + 64, TEAL, s > 2 ? NH2 + PLUS : NH2));
        if (s === 2) out.push(bond(X, Y, X + 62, Y, true), text("lab", X + 74, Y + 5, "O"));
        else out.push(bond(X, Y, X + 58, Y), group(X + 76, Y, BROWN, s === 3 ? "NH" : NH2));
        if (s === 3) {
          out.push(bond(X + 94, Y, X + 116, Y), '<rect x="' + (X + 116) + '" y="' + (Y - 26) + '" width="118" height="52" rx="10" stroke-width="1.6" fill="' + BROWN + '" fill-opacity="0.10" ' + ink("stroke", BROWN) + "/>");
          out.push(text("lab", X + 175, Y - 3, vi ? "phần carbon" : "carbon part"), text("lab", X + 175, Y + 15, vi ? "của aspartate" : "of aspartate"));
        }
        if (s === 4) out.push('<rect x="' + (X + 136) + '" y="' + (Y + 60) + '" width="104" height="36" rx="10" stroke-width="1.6" fill="' + BROWN + '" fill-opacity="0.10" ' + ink("stroke", BROWN) + "/>", text("lab", X + 188, Y + 83, "fumarate"));
        if (s === 2) out.push(text("lab", X + 160, Y + 83, vi ? "phosphate rời đi" : "phosphate leaves"));
      }
      if (s === 1) {
        out.push(group(222, Y, TEAL, "H\u2082N"), bond(242, Y, 290, Y), bond(290, Y, 290, Y + 44, true), text("lab", 290, Y + 60, "O"), bond(290, Y, 330, Y), text("lab", 366, Y + 5, "OPO\u2083\u00b2\u207b"));
        out.push(text("lab", 310, 34, "carbamoyl phosphate"));
      }
      if (s === 5) {
        out.push(group(262, Y, TEAL, "H\u2082N"), bond(282, Y, 324, Y), bond(324, Y, 324, Y + 44, true), text("lab", 324, Y + 60, "O"), bond(324, Y, 366, Y), group(386, Y, BROWN, NH2));
        out.push(text("lab", 324, 34, "urea"));
      }
      // the bonds that were paid, and the two colours
      for (i = 0; i < m.paid; i += 1) out.push('<circle ' + ink("fill", "#86198F") + ' cx="' + (26 + 18 * i) + '" cy="' + (H - 60) + '" r="6"/>');
      out.push('<circle fill="' + TEAL + '" fill-opacity="0.45" cx="26" cy="' + (H - 20) + '" r="8"/>', text("lab", 40, H - 15, vi ? "N từ ammonium tự do" : "N from free ammonium", "start"));
      out.push('<circle fill="' + BROWN + '" fill-opacity="0.45" cx="246" cy="' + (H - 20) + '" r="8"/>', text("lab", 260, H - 15, vi ? "N từ aspartate" : "N from aspartate", "start"));
      return out.join("");
    },
  };
})());
