/* P7, chapter 7: a fast and a slow electrode, and the crossings that go out and in. See figure.yaml. */
chbFigure("p7-count-both-ways", (function () {
  var OXIDIZED = "#B45309", REDUCED = "#86198F", METAL = "#57606B", WATER = "#1F6FB8", ELECTRON = "#0F6868", GREY = "#6B7280", INK = "#111827", B = 96485.33212 / (8.314462618 * 298.15);
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function f1(x) { return x.toFixed(1); }
  function text(x, y, words, more, hex) { return '<text class="num" x="' + f1(x) + '" y="' + f1(y) + '" ' + (more || "") + (hex ? ' style="' + ink("fill", hex) + '"' : "") + ">" + words + "</text>"; }
  function way(pts) { return pts.map(function (p) { return f1(p[0]) + "," + f1(p[1]); }).join(" "); }
  function path(pts, hex, width, more) { return '<polyline points="' + way(pts) + '" fill="none" stroke-width="' + width + '" ' + (more || "") + ' style="' + ink("stroke", hex) + '"/>'; }
  function middle(x, y, words, hex) { return text(x, y, words, 'text-anchor="middle"', hex); }
  /* one crossing: a dot and an arrow. seen: 1 for a whole crossing, less for a part of one (the counts are means) */
  function cross(border, y, out, seen) {
    var a = out ? border - 14 : border + 58, b = out ? border + 52 : border - 26, s = out ? 1 : -1, hex = out ? REDUCED : OXIDIZED;
    return '<g opacity="' + (0.15 + 0.85 * seen).toFixed(2) + '">' + path([[a, y], [b - 4 * s, y]], hex, 1.6, out ? 'stroke-dasharray="4 2.5"' : "") +
      '<polygon points="' + way([[b, y], [b - 6 * s, y - 3], [b - 6 * s, y + 3]]) + '" style="' + ink("fill", hex) + '"/><circle cx="' + f1(out ? border - 19 : border - 31) + '" cy="' + f1(y) + '" r="2.8" fill="' + ELECTRON + '"/></g>';
  }
  function side(x0, name, out, into, t, words) {
    var border = x0 + 95, rows = [], k, s, y;
    for (k = 0; k < Math.max(out, into); k++) {
      if (k < out) rows.push([true, Math.min(1, out - k)]);
      if (k < into) rows.push([false, Math.min(1, into - k)]);
    }
    y = 124 - 8.6 * (rows.length - 1) / 2;
    s = '<rect x="' + x0 + '" y="46" width="95" height="156" fill="' + METAL + '" fill-opacity="0.2"/><rect x="' + border + '" y="46" width="123" height="156" fill="' + WATER + '" fill-opacity="0.13"/>' +
      path([[border, 46], [border, 202]], METAL, 1.2) + path([[x0 + 30, 46], [x0 + 30, 23], [x0 + 46, 23]], INK, 1.2) +
      '<circle cx="' + (x0 + 66) + '" cy="23" r="19" fill="none" stroke-width="1.4" style="' + ink("stroke", INK) + '"/>' + middle(x0 + 66, 27, t.num(into - out, 1)) + text(x0 + 92, 27, name);
    rows.forEach(function (r, i) { s += cross(border, y + 8.6 * i, r[0], r[1]); });
    return s + text(x0 + 6, 197, words[0]) + text(x0 + 212, 197, words[1], 'text-anchor="end"') + middle(x0 + 109, 220, words[2] + t.num(out, 1), REDUCED) + middle(x0 + 109, 239, words[3] + t.num(into, 1), OXIDIZED);
  }
  function net(rest, mv) { return 2 * rest * Math.sinh(B * mv / 2000); }
  return {
    view: "0 0 476 250",
    model: function (v) { return { fast: net(v.n, v.push), slow: net(1, v.push), say: v.push > 0 ? "into" : v.push < 0 ? "out" : "rest" }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", up = Math.exp(B * v.push / 2000), words = vi ? ["kim loại", "nước", "ra khỏi kim loại: ", "vào kim loại: "] : ["metal", "water", "out of the metal: ", "into the metal: "];
      return '<rect class="bg" x="0" y="0" width="476" height="250"/>' + side(10, vi ? "điện cực nhanh" : "fast electrode", v.n / up, v.n * up, t, words) + side(248, vi ? "điện cực chậm" : "slow electrode", 1 / up, up, t, words);
    }
  };
})());
