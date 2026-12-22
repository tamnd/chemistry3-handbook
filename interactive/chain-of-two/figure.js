/* F1, chapter 7: A -> B -> C with two constants that the reader sets. The formulas are eq:req-chain and eq:req-tmax of the text; for equal
   constants the limit k t exp(-k t). The still twin is figs/F1/f1-07-chain.py. */
chbFigure("chain-of-two", (function () {
  var W = 420, H = 262, X0 = 40, Y0 = 220, DX = 8.6, DY = 1.8, END = 40, CA = "#4C7391", CB = "#B3471B", CC = "#0F6868";
  function X(t) { return X0 + DX * t; }
  function Y(p) { return Y0 - DY * p; }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function a(t, v) { return 100 * Math.exp(-v.p * t); }
  function b(t, v) {
    return Math.abs(v.p - v.q) < 1e-9 ? 100 * v.p * t * Math.exp(-v.p * t) : 100 * v.p / (v.q - v.p) * (Math.exp(-v.p * t) - Math.exp(-v.q * t));
  }
  function text(c, x, y, s, anchor, more) {
    return "<text " + (c ? 'class="' + c + '" ' : "") + (more || "") + ' x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function line(more, x1, y1, x2, y2) {
    return "<line " + more + ' x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"/>';
  }
  function curve(f, hex) {
    var d = [], t;
    for (t = 0; t <= END + 1e-9; t += 0.25) d.push((t ? "L" : "M") + X(t).toFixed(1) + " " + Y(f(t)).toFixed(1));
    return '<path fill="none" stroke-width="2.2" ' + ink("stroke", hex) + ' d="' + d.join("") + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var same = Math.abs(v.p - v.q) < 1e-9, t = same ? 1 / v.p : Math.log(v.q / v.p) / (v.q - v.p);
      var A = a(t, v), B = b(t, v);
      return { top: t, a: A, b: B, c: 100 - A - B, say: v.p >= 2.999 * v.q ? "piles" : v.q >= 2.999 * v.p ? "low" : "near" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", i, p, y;
      for (i = 0; i <= END; i += 10) out.push(line('class="tick"', X(i), Y0, X(i), Y0 + 4), text("num", X(i), Y0 + 16, i));
      for (p = 0; p <= 100; p += 25) out.push(line('class="grid"', X0, Y(p), X(END), Y(p)), text("num", X0 - 7, Y(p) + 3.5, p, "end"));
      out.push(line('class="axis"', X0, Y0, X(END) + 6, Y0), line('class="axis"', X0, Y0, X0, Y(100) - 8));
      out.push(text("lab", X(END), Y0 + 32, vi ? "phút" : "minutes", "end"), text("lab", X0 - 8, Y(100) - 14, vi ? "phần trăm lượng ban đầu" : "percent of the start", "start"));
      out.push(line('stroke-width="1.2" stroke-dasharray="4 3" stroke="currentColor"', X(m.top), Y0, X(m.top), Y(100)));
      out.push(curve(function (s) { return a(s, v); }, CA), curve(function (s) { return 100 - a(s, v) - b(s, v); }, CC), curve(function (s) { return b(s, v); }, CB));
      [[m.a, CA], [m.b, CB], [m.c, CC]].forEach(function (q) { out.push('<circle r="4" ' + ink("fill", q[1]) + ' cx="' + X(m.top).toFixed(1) + '" cy="' + Y(q[0]).toFixed(1) + '"/>'); });
      // the three letters stand in a fixed key, so that they never lie on a curve
      ["A", "B", "C"].forEach(function (name, j) {
        y = X0 + 150 + 44 * j;
        out.push(line('stroke-width="2.6" ' + ink("stroke", [CA, CB, CC][j]), y, 12, y + 16, 12), text("", y + 26, 16, name, "middle", 'font-size="12" ' + ink("fill", [CA, CB, CC][j])));
      });
      return out.join("");
    },
  };
})());
