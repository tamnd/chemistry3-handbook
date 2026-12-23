/* A2, chapter 3: the pattern of up to four chlorine and four bromine atoms; see figure.yaml. The still picture is
   figs/A2/a2-03-pattern-builder.py. */
chbFigure("halogen-patterns", (function () {
  var W = 400, H = 200, MASS = "#B45309", X0 = 46, X1 = 384, TOP = 34, FOOT = 152;
  function paint(kind, hex, part, mix) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + " " + part + "%, " + mix + ')"'; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function Y(h, top) { return FOOT - (FOOT - TOP) * h / top; }
  function bar(x, h, top, wide) {
    return '<rect x="' + (x - wide / 2).toFixed(2) + '" y="' + Y(h, top).toFixed(2) + '" width="' + wide + '" height="' + (FOOT - Y(h, top)).toFixed(2) + '" ' +
      paint("fill", MASS, 82, "var(--ink, #1a1a1a)") + "/>";
  }
  function frame(marks, top, t) {
    var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
    marks.forEach(function (h) {
      out.push('<line class="grid" x1="' + X0 + '" x2="' + X1 + '" y1="' + t.f2(Y(h, top)) + '" y2="' + t.f2(Y(h, top)) + '"/>');
      out.push(text("num", X0 - 6, Y(h, top) + 3.5, h, "end"));
    });
    out.push('<line class="axis" x1="' + X0 + '" x2="' + X1 + '" y1="' + FOOT + '" y2="' + FOOT + '"/>');
    out.push('<line class="axis" x1="' + X0 + '" x2="' + X0 + '" y1="' + FOOT + '" y2="' + (TOP - 6) + '"/>');
    return out;
  }
  var CL = 0.2424, BR = 0.4931;
  function pattern(a, b) {
    var p = [1], i, j, s, q, most;
    for (i = 0; i < a + b; i++) {
      s = i < a ? CL : BR; q = p.map(function (x) { return x * (1 - s); }); q.push(0);
      for (j = 0; j < p.length; j++) q[j + 1] += p[j] * s;
      p = q;
    }
    most = Math.max.apply(null, p);
    return p.map(function (x) { return 100 * x / most; });
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = pattern(v.cl, v.br);
      return { m0: p[0], m2: p[1] || 0, m4: p[2] || 0, bars: p.length, say: v.cl ? (v.br ? "mixed" : "chlorine") : (v.br ? "bromine" : "empty") };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = frame([0, 50, 100], 100, t);
      pattern(v.cl, v.br).forEach(function (h, j) {
        var x = X0 + (X1 - X0) * (j + 0.6) / 9.2;
        out.push(bar(x, h, 100, 14));
        out.push(text("num", x, Y(h, 100) - 4, h < 1 ? t.num(h, 1) : t.num(h, 0)));
        out.push(text("num", x, FOOT + 15, j ? "M+" + 2 * j : "M"));
      });
      out.push(text("lab", 6, 16, vi ? "% của vạch cao nhất" : "% of the tallest bar", "start"));
      out.push(text("lab", (X0 + X1) / 2, FOOT + 34, vi ? "số đơn vị nặng hơn ion nhẹ nhất" : "units above the lightest ion"));
      return out.join("");
    }
  };
})());
