/* P9, chapter 9: two model curves over the angle of one double bond; see figure.yaml. The numbers are those of data/P9/crossing-model/extract/hinge.csv. */
chbFigure("a-hinge-in-light", (function () {
  var W = 480, H = 330, X0 = 46, X1 = 306, Y0 = 268, Y1 = 40, BENT = 50, TOP = 150, FLAT = 325, TURNED = 160, UP = "#B45309", LOW = "#1F2328", DONE = "#15803D";
  /* the height of the hill for which the lower curve has its top at TOP */
  var d = TOP - BENT / 2, HILL = (d + Math.sqrt(d * d - BENT * BENT / 4)) / 2;
  function cos(a) { return Math.cos(a * Math.PI / 180); }
  function low(a) { var c = cos(a); return BENT / 2 * (1 + c) + HILL * (1 - c * c); }
  function high(a) { var c = cos(a); return TURNED + (FLAT - TURNED) * c * c; }
  function px(a) { return X0 + (X1 - X0) * a / 180; }
  function py(e) { return Y0 - (Y0 - Y1) * e / 350; }
  function ink(kind, hex) { return hex === LOW ? kind + ":var(--ink, #1a1a1a)" : kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function word(x, y, s, side, hex, bold) { return '<text class="lab" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + side + '" style="' + (hex ? ink("fill", hex) : "") + (bold ? ";font-weight:700" : "") + '">' + s + "</text>"; }
  function line(x1, y1, x2, y2, hex, w, more) { return '<line x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '" style="stroke-width:' + w + ";" + ink("stroke", hex) + (more || "") + '"/>'; }
  function curve(f, hex) {
    var s = "", a;
    for (a = 0; a <= 180; a += 3) s += (a ? " L" : "M") + px(a).toFixed(1) + " " + py(f(a)).toFixed(1);
    return '<path d="' + s + '" style="fill:none;stroke-width:2.4;' + ink("stroke", hex) + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = v.angle;
      return { ground: low(a), excited: high(a), gap: high(a) - low(a), say: a <= 5 ? "start" : a < 80 ? "slope" : a <= 100 ? "funnel" : a < 175 ? "far" : "end" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", a = v.angle, up = a <= 90, hue = up ? UP : DONE, x = px(a), out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      out += '<path class="axis" d="M' + X0 + " " + Y1 + " V" + Y0 + " H" + X1 + '" fill="none"/>';
      [0, 100, 200, 300].forEach(function (e) { out += '<line class="axis" x1="' + (X0 - 5) + '" x2="' + X0 + '" y1="' + py(e).toFixed(1) + '" y2="' + py(e).toFixed(1) + '"/><text class="num" x="' + (X0 - 8) + '" y="' + (py(e) + 4).toFixed(1) + '" text-anchor="end">' + e + "</text>"; });
      [0, 45, 90, 135, 180].forEach(function (g) { out += '<line class="axis" x1="' + px(g).toFixed(1) + '" x2="' + px(g).toFixed(1) + '" y1="' + Y0 + '" y2="' + (Y0 + 5) + '"/><text class="num" x="' + px(g).toFixed(1) + '" y="' + (Y0 + 19) + '" text-anchor="middle">' + g + "°</text>"; });
      out += word(8, 24, vi ? "năng lượng, kJ/mol" : "energy, kJ/mol", "start") + word((X0 + X1) / 2, Y0 + 42, vi ? "góc của liên kết đôi" : "angle of the double bond", "middle");
      out += curve(high, UP) + curve(low, LOW) + word(px(171), py(343), vi ? "trạng thái kích thích" : "excited", "end", UP, true) + word(px(22), py(8), vi ? "trạng thái cơ bản" : "ground", "start", LOW, true);
      out += line(x, py(m.excited), x, py(m.ground), hue, 1.4, ";stroke-dasharray:4 3");
      out += '<circle cx="' + x.toFixed(1) + '" cy="' + py(up ? m.excited : m.ground).toFixed(1) + '" r="7" style="stroke:none;' + ink("fill", hue) + '"/>';
      /* the hinge: the bond in the middle, the left arm stays, the right arm turns about the bond */
      var cx = 398, cy = 136, r = 48, k = 66, q = cos(a), tip = cy - r * q;
      out += '<ellipse cx="' + (cx + k / 2 + 20) + '" cy="' + cy + '" rx="9" ry="' + r + '" style="fill:none;stroke-width:1;stroke-dasharray:3 3;' + ink("stroke", "#6B7280") + '"/>';
      out += line(cx - k / 2, cy - 4, cx + k / 2, cy - 4, LOW, 3) + line(cx - k / 2, cy + 4, cx + k / 2, cy + 4, LOW, 3, up && a > 45 || !up && a < 135 ? ";stroke-dasharray:5 4" : "");
      out += line(cx - k / 2, cy, cx - k / 2 - 20, cy - r, LOW, 4) + line(cx + k / 2, cy, cx + k / 2 + 20 + 9 * Math.sin(a * Math.PI / 180), tip, hue, 4);
      out += '<circle cx="' + (cx - k / 2 - 20) + '" cy="' + (cy - r) + '" r="8" style="stroke:none;' + ink("fill", LOW) + '"/><circle cx="' + (cx + k / 2 + 20 + 9 * Math.sin(a * Math.PI / 180)).toFixed(1) + '" cy="' + tip.toFixed(1) + '" r="8" style="stroke:none;' + ink("fill", hue) + '"/>';
      return out + word(cx, 228, vi ? "khoảng cách" : "gap", "middle", hue, true) + word(cx, 248, t.num(m.gap, 0) + " kJ/mol", "middle", hue, true);
    },
  };
})());
