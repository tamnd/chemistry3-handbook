/* P9, chapter 9: molecules that turn in light, out of the straight form and back, as the widths of two arrows; see figure.yaml. */
chbFigure("two-streams-at-rest", (function () {
  var W = 480, H = 270, OUT = 3000, BACK = 525, STRAIGHT = "#0E7490", BENT = "#7C3AED", UNIT = 0.026, X1 = 128, X2 = 352;
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function word(x, y, s, hex, bold) { return '<text class="lab" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="middle" style="' + (hex ? ink("fill", hex) : "") + (bold ? ";font-weight:700" : "") + '">' + s + "</text>"; }
  function stream(x, to, y, w, hex) {
    var s = to > x ? 1 : -1, n = to - s * 18, h = w / 2, r = h + 7;
    if (w < 0.05) return "";
    return '<polygon points="' + [[x, y - h], [n, y - h], [n, y - r], [to, y], [n, y + r], [n, y + h], [x, y + h]].map(function (p) { return p[0].toFixed(1) + "," + p[1].toFixed(2); }).join(" ") + '" style="fill-opacity:0.45;stroke-width:1;' + ink("fill", hex) + ";" + ink("stroke", hex) + '"/>';
  }
  function pool(x, share, name, hex) {
    var top = 50, deep = 160, h = deep * share / 100;
    return '<rect x="' + x + '" y="' + (top + deep - h).toFixed(1) + '" width="96" height="' + h.toFixed(1) + '" style="fill-opacity:0.35;stroke:none;' + ink("fill", hex) + '"/>' +
      '<path d="M' + x + " " + top + " V" + (top + deep) + " H" + (x + 96) + " V" + top + '" style="fill:none;stroke-width:2.2;stroke:var(--ink, #1a1a1a)"/>' + word(x + 48, top + deep + 24, name, hex, true);
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var go = OUT * (100 - v.bent) / 100, back = BACK * v.bent / 100;
      return { go: go, back: back, net: go - back, say: Math.abs(go - back) < 5 ? "rest" : go > back ? "more" : "less" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      out += pool(18, 100 - v.bent, (vi ? "thẳng " : "straight ") + t.num(100 - v.bent, 1) + " %", STRAIGHT) + pool(366, v.bent, (vi ? "cong " : "bent ") + t.num(v.bent, 1) + " %", BENT);
      out += stream(X1, X2, 98, UNIT * m.go, STRAIGHT) + stream(X2, X1, 178, UNIT * m.back, BENT);
      return out + word(240, 34, (vi ? "sang dạng cong: " : "to the bent form: ") + t.num(m.go, 0), STRAIGHT, true) + word(240, 214, (vi ? "trở lại: " : "back again: ") + t.num(m.back, 0), BENT, true);
    },
  };
})());
