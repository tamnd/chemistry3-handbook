/* P8, chapter 6: the BET equation. Left the uptake in full layers against the relative pressure, right the shares of the seats with
   no, one, two, and three or more molecules; see figure.yaml. The still picture is figs/P8/p8-06-stairs.py (what_c). */
chbFigure("what-c-does", (function () {
  var W = 420, H = 250, X0 = 38, X1 = 262, Y0 = 208, Y1 = 28, SEAT = "#15803D", PRICE = "#B45309";

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, a) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (a || "middle") + '">' + s + "</text>"; }
  function held(x, c) { return c * x / ((1 - x) * (1 + (c - 1) * x)); }
  function px(x) { return X0 + (X1 - X0) * x / 0.8; }
  function py(n) { return Y0 - (Y0 - Y1) * n / 3; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var c = Math.pow(10, v.lc), x = v.x, s0 = (1 - x) / (1 - x + c * x), s1 = c * x * s0, s2 = x * s1;
      return { c: c, n: held(x, c), empty: 100 * s0, one: 100 * s1, two: 100 * s2, more: 100 * Math.max(0, 1 - s0 - s1 - s2),
        knee: 1 / (1 + Math.sqrt(c)), say: c <= 2 ? "none" : c < 30 ? "round" : "sharp" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, x, n, d = [];
      out.push(text("lab", 6, 14, vi ? "lượng giữ, tính bằng lớp đầy" : "uptake in full layers", "start"));
      [0, 1, 2, 3].forEach(function (q) {
        out.push('<line class="grid" x1="' + X0 + '" x2="' + X1 + '" y1="' + py(q).toFixed(1) + '" y2="' + py(q).toFixed(1) + '"/>');
        out.push(text("num", X0 - 6, py(q) + 4, t.num(q, 0), "end"));
      });
      [0, 0.2, 0.4, 0.6, 0.8].forEach(function (q) { out.push(text("num", px(q), Y0 + 15, t.num(q, 1))); });
      out.push('<line class="axis" x1="' + X0 + '" x2="' + X1 + '" y1="' + Y0 + '" y2="' + Y0 + '"/>', '<line class="axis" x1="' + X0 + '" x2="' + X0 + '" y1="' + Y0 + '" y2="' + Y1 + '"/>');
      out.push(text("lab", (X0 + X1) / 2, Y0 + 33, vi ? "áp suất tương đối x" : "relative pressure x"));
      for (k = 0; k <= 400; k += 1) {
        x = 0.8 * (k / 400) * (k / 400);
        n = held(x, m.c);
        if (n > 3) break;
        d.push((k ? "L" : "M") + px(x).toFixed(1) + " " + py(n).toFixed(1));
      }
      out.push('<path fill="none" stroke-width="2.4" ' + ink("stroke", SEAT) + ' d="' + d.join("") + '"/>');
      out.push('<circle r="4" fill="none" stroke-width="1.6" ' + ink("stroke", PRICE) + ' cx="' + px(m.knee).toFixed(1) + '" cy="' + py(1).toFixed(1) + '"/>');
      var over = m.n > 3;
      out.push('<line class="ref" x1="' + px(v.x).toFixed(1) + '" x2="' + px(v.x).toFixed(1) + '" y1="' + Y0 + '" y2="' + py(Math.min(3, m.n)).toFixed(1) + '"/>');
      if (!over) out.push('<circle r="4.2" ' + ink("fill", SEAT) + ' cx="' + px(v.x).toFixed(1) + '" cy="' + py(m.n).toFixed(1) + '"/>');
      // the seats
      var names = vi ? ["ba hay hơn", "hai", "một", "trống"] : ["three or more", "two", "one", "empty"], shares = [m.more, m.two, m.one, m.empty], tone = [0.95, 0.65, 0.35, 0], y = Y1;
      out.push(text("lab", 278, 14, vi ? "chỗ ngồi" : "the seats", "start"));
      shares.forEach(function (s, i) {
        var h = (Y0 - Y1) * s / 100, row = Y1 + 22 + 42 * i;
        out.push('<rect x="278" y="' + y.toFixed(1) + '" width="30" height="' + h.toFixed(1) + '" fill-opacity="' + tone[i] + '" ' + ink("fill", SEAT) + "/>");
        y += h;
        out.push('<rect x="318" y="' + (row - 9) + '" width="10" height="10" fill-opacity="' + tone[i] + '" stroke-width="0.8" stroke="' + SEAT + '" ' + ink("fill", SEAT) + "/>");
        out.push(text("lab", 333, row, names[i], "start"), text("num", 333, row + 15, t.num(s, 0) + " %", "start"));
      });
      out.push('<rect class="axis" fill="none" x="278" y="' + Y1 + '" width="30" height="' + (Y0 - Y1) + '"/>');
      return out.join("");
    },
  };
})());
