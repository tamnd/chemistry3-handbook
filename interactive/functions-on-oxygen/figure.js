/* Q2, chapter 3: the functions of one oxygen atom on the ladder of Dunning, with and without wide functions; see figure.yaml. */
chbFigure("functions-on-oxygen", (function () {
  var W = 460, H = 290, X0 = 92, KINDS = "spdfgh", GREY = "#6B7280", BLUE = "#1D4ED8", ORANGE = "#B45309";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function shells(l, x, wide) { return l <= x ? x + 1 - l + (wide ? 1 : 0) : 0; }
  function atom(x, wide) { var n = 0, l; for (l = 0; l <= x; l += 1) n += shells(l, x, wide) * (2 * l + 1); return n; }
  function cloud(x, y, l, r) {
    var out = "", i, j, a, s, d;
    if (l === 0) return '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + (0.65 * r).toFixed(1) + '" fill-opacity="0.55" ' + ink("fill", BLUE) + "/>";
    for (i = 0; i < 2 * l; i += 1) {
      d = "";
      for (j = -8; j <= 8; j += 1) {
        a = Math.PI * i / l - Math.PI / 2 + Math.PI * j / (16 * l);
        s = r * Math.pow(Math.max(0, Math.cos(Math.PI * j / 16)), 0.8);
        d += (j > -8 ? "L" : "M") + (x + s * Math.cos(a)).toFixed(1) + " " + (y + s * Math.sin(a)).toFixed(1);
      }
      out += '<path d="' + d + 'Z" fill-opacity="0.55" ' + ink("fill", i % 2 ? ORANGE : BLUE) + "/>";
    }
    return out;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var x = Math.round(v.rung), wide = Math.round(v.wide) === 1, o = atom(x, wide), h = atom(x - 1, wide);
      return { oxygen: o, hydrogen: h, water: o + 2 * h, say: wide ? "wide" : x === 2 ? "double" : x === 5 ? "large" : "step" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", x = Math.round(v.rung), wide = Math.round(v.wide) === 1, out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', l, i, n, y, at;
      out += text("num", 12, 18, vi ? "oxy trong " + (wide ? "aug-" : "") + "cc-pV" + ["D", "T", "Q", "5"][x - 2] + "Z" : "oxygen in " + (wide ? "aug-" : "") + "cc-pV" + ["D", "T", "Q", "5"][x - 2] + "Z", "start");
      out += text("num", 448, 18, vi ? "số hàm" : "functions", "end");
      for (l = 0; l <= x; l += 1) {
        y = 48 + 44 * l;
        n = shells(l, x, wide);
        out += text("num", 12, y + 5, (vi ? "loại " : "kind ") + KINDS.charAt(l), "start");
        for (i = 0; i < n; i += 1) {
          at = X0 + 42 * i;
          out += cloud(at, y, l, 17);
          if (wide && i === n - 1) out += '<circle cx="' + at + '" cy="' + y + '" r="20.5" fill="none" stroke-width="1.2" stroke-dasharray="3 3" ' + ink("stroke", GREY) + "/>";
        }
        out += text("num", 448, y + 5, n + " × " + (2 * l + 1) + " = " + n * (2 * l + 1), "end");
      }
      if (wide) out += text("num", 230, 18, vi ? "vòng nét đứt: hàm rộng" : "dashed rings: wide", "middle");
      return out;
    },
  };
})());
