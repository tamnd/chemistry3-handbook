/* O2, chapter 12: the free share of an amine against the pH, and 100 molecules beside the curve. See figure.yaml. */
chbFigure("free-and-salt", (function () {

  var W = 460, H = 280, X = 46, Y = 236, WIDE = 232, HIGH = 190, VIOLET = "#86198F", BROWN = "#B45309";

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function bar(x1, y1, x2, y2, hex, w, extra) { return line("", x1, y1, x2, y2, ' stroke-width="' + w + '" ' + ink("stroke", hex) + (extra || "")); }
  function share(ph, p) { return 1 / (1 + Math.pow(10, p - ph)); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var f = share(v.ph, v.p), d = v.ph - v.p;
      return { free: 100 * f, ion: 100 * share(v.p, v.ph), say: Math.abs(d) < 0.05 ? "half" : d < -2 ? "salt" : d > 2 ? "free" : d > 0 ? "more" : "less" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], path = [], k, x, y, n = Math.round(m.free);
      function px(ph) { return X + WIDE * ph / 14; }
      function py(f) { return Y - HIGH * f; }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      [0, 0.5, 1].forEach(function (f) { out.push(line("grid", X, py(f), X + WIDE, py(f)), text("num", X - 6, py(f) + 4, t.num(100 * f, 0), "end")); });
      for (k = 0; k <= 14; k += 2) out.push(line("axis", px(k), Y, px(k), Y + 4), text("num", px(k), Y + 16, t.num(k, 0)));
      out.push(line("axis", X, Y, X + WIDE, Y), line("axis", X, Y, X, py(1.06)));
      out.push(text("lab", X + WIDE / 2, Y + 34, "pH"), text("lab", X - 6, py(1.06) - 8, vi ? "% tự do" : "% free", "start"));
      for (k = 0; k <= 140; k++) path.push(t.f2(px(k / 10)) + "," + t.f2(py(share(k / 10, v.p))));
      out.push('<polyline fill="none" stroke-width="2.4" ' + ink("stroke", VIOLET) + ' points="' + path.join(" ") + '"/>');
      out.push(bar(px(v.p), Y, px(v.p), py(0.5), VIOLET, 1, ' stroke-dasharray="3 3"'), bar(px(v.ph), Y, px(v.ph), py(1), BROWN, 1.4));
      out.push('<circle r="5" cx="' + t.f2(px(v.ph)) + '" cy="' + t.f2(py(m.free / 100)) + '" ' + ink("fill", VIOLET) + "/>");
      for (k = 0; k < 100; k++) {                                            // 100 molecules, the free ones from the top
        x = 306 + 15 * (k % 10);
        y = py(1) + 5 + 18.6 * Math.floor(k / 10);
        out.push('<circle r="5" cx="' + x + '" cy="' + t.f2(y) + '" stroke-width="1.1" fill-opacity="0.3" ' + (k < n ? ink("stroke", VIOLET) + ' fill="' + VIOLET + '"' : ink("stroke", BROWN) + ' fill="' + BROWN + '"') + "/>");
        if (k >= n) out.push(bar(x - 2.4, y, x + 2.4, y, BROWN, 1.2), bar(x, y - 2.4, x, y + 2.4, BROWN, 1.2));
      }
      out.push(text("lab", 373, Y + 16, vi ? t.num(n, 0) + " trên 100 tự do" : t.num(n, 0) + " of 100 are free"));
      return out.join("");
    },
  };
})());
