/* P10, chapter 9: the same stream through a small pool and a large one, both right behind a marked source; see figure.yaml. */
chbFigure("small-pool-large-pool", (function () {
  var W = 480, H = 300, STREAM = 10, SMALL = 10, END = 20, X0 = 262, X1 = 454, Y0 = 250, Y1 = 40, ONE = "#B45309", TWO = "#1D4ED8", GREY = "#6B7280";
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function word(x, y, s, side, hex, bold) { return '<text class="lab" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + side + '" style="' + (hex ? ink("fill", hex) : "") + (bold ? ";font-weight:700" : "") + '">' + s + "</text>"; }
  function line(x, y, u, w) { return '<path d="M' + x.toFixed(1) + " " + y.toFixed(1) + " L" + u.toFixed(1) + " " + w.toFixed(1) + '" style="fill:none;stroke-width:1;stroke:var(--ink, #1a1a1a)"/>'; }
  function share(pool, t) { return 100 * (1 - Math.exp(-t * STREAM / pool)); }
  function px(t) { return X0 + (X1 - X0) * t / END; }
  function py(s) { return Y0 - (Y0 - Y1) * s / 100; }
  function box(mid, low, pool, s, hex) {
    var side = 12 * Math.sqrt(pool), x = mid - side / 2, y = low - side, h = side * s / 100;
    return '<rect x="' + x.toFixed(1) + '" y="' + (low - h).toFixed(1) + '" width="' + side.toFixed(1) + '" height="' + h.toFixed(1) + '" style="fill-opacity:0.45;' + ink("fill", hex) + '"/>' +
      '<rect x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" width="' + side.toFixed(1) + '" height="' + side.toFixed(1) + '" style="fill:none;stroke-width:1.8;stroke:var(--ink, #1a1a1a)"/>';
  }
  function curve(pool, hex) {
    var d = [], j;
    for (j = 0; j <= 100; j++) d.push(px(j / 5).toFixed(1) + " " + py(share(pool, j / 5)).toFixed(1));
    return '<path d="M' + d.join(" L") + '" style="fill:none;stroke-width:2;' + ink("stroke", hex) + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = share(SMALL, v.time), b = share(v.large, v.time);
      return { small: a, big: b, need: v.large / STREAM, say: v.time === 0 ? "start" : a - b >= 20 ? "apart" : "near" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k;
      out += '<rect x="10" y="122" width="38" height="38" rx="5" style="fill-opacity:0.6;' + ink("fill", TWO) + '"/>' + word(29, 178, vi ? "nguồn" : "source", "middle");
      out += '<path d="M54 134 L112 74 M54 148 L' + (136 - 6 * Math.sqrt(v.large)).toFixed(1) + " " + (254 - 6 * Math.sqrt(v.large)).toFixed(1) + '" style="fill:none;stroke-width:2;' + ink("stroke", GREY) + '"/>';
      out += box(142, 82, SMALL, m.small, ONE) + word(142, 100, t.num(m.small, 0) + " %", "middle", ONE, true) + word(142, 34, t.num(SMALL, 0) + (vi ? " đơn vị" : " units"), "middle");
      out += box(142, 254, v.large, m.big, TWO) + word(142, 274, t.num(m.big, 0) + " %", "middle", TWO, true) + word(142, 292, t.num(v.large, 0) + (vi ? " đơn vị" : " units"), "middle");
      out += line(X0, Y0, X1, Y0) + line(X0, Y0, X0, Y1);
      for (k = 0; k <= 20; k += 5) out += line(px(k), Y0, px(k), Y0 + 4) + word(px(k), Y0 + 18, t.num(k, 0), "middle");
      for (k = 0; k <= 100; k += 50) out += line(X0 - 4, py(k), X0, py(k)) + word(X0 - 8, py(k) + 4, t.num(k, 0), "end");
      out += word((X0 + X1) / 2, Y0 + 38, vi ? "thời gian, phút" : "time, min", "middle") + word(X0 - 30, Y1 - 16, vi ? "phần có đánh dấu, %" : "marked share, %", "start");
      out += curve(SMALL, ONE) + curve(v.large, TWO) + '<path d="M' + px(v.time).toFixed(1) + " " + Y0 + " V" + Y1 + '" style="fill:none;stroke-width:1.2;stroke-dasharray:4 3;stroke:var(--ink, #1a1a1a)"/>';
      return out + '<circle cx="' + px(v.time).toFixed(1) + '" cy="' + py(m.small).toFixed(1) + '" r="4.5" style="' + ink("fill", ONE) + '"/><circle cx="' + px(v.time).toFixed(1) + '" cy="' + py(m.big).toFixed(1) + '" r="4.5" style="' + ink("fill", TWO) + '"/>';
    },
  };
})());
