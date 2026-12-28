/* P10, chapter 3: 1000 mothers, their daughters and the stable atoms after them, for two half-lives that can be chosen; see figure.yaml.
   Still picture: figs/P10/p10-03-chain.py. */
chbFigure("daughter-rises-and-falls", (function () {
  var W = 420, H = 270, X0 = 52, X1 = 404, Y0 = 222, Y1 = 48, MOTHER = "#0F766E", CHILD = "#C2410C", GREY = "#6B7280";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, a) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (a || "middle") + '">' + s + "</text>"; }
  function line(x1, y1, x2, y2, a) { return "<line " + a + ' x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"/>'; }
  function mothers(v, h) { return 1000 * Math.pow(2, -h / v.mother); }
  function daughters(v, h) {
    var a = Math.LN2 / v.mother, b = Math.LN2 / v.daughter;
    if (v.mother === v.daughter) return 1000 * a * h * Math.exp(-a * h);
    return 1000 * a / (b - a) * (Math.exp(-a * h) - Math.exp(-b * h));
  }
  function px(h) { return X0 + h / 48 * (X1 - X0); }
  function py(n) { return Y0 - n / 1000 * (Y0 - Y1); }
  function curve(f) { var k, d = ""; for (k = 0; k <= 96; k += 1) d += (k ? "L" : "M") + px(k / 2).toFixed(1) + " " + py(f(k / 2)).toFixed(1); return d; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = Math.LN2 / v.mother, b = Math.LN2 / v.daughter, top = a === b ? 1 / a : Math.log(b / a) / (b - a);
      return { top: top, high: daughters(v, top), left: mothers(v, top), say: a === b ? "same" : a < b ? "mother-slower" : "daughter-slower" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, x = X0;
      for (k = 0; k <= 1000; k += 250) out.push(line(X0 - 4, py(k), X0, py(k), 'class="axis"'), text("num", X0 - 8, py(k) + 4, t.num(k, 0), "end"));
      for (k = 0; k <= 48; k += 12) out.push(line(px(k), Y0, px(k), Y0 + 4, 'class="axis"'), text("num", px(k), Y0 + 17, String(k)));
      out.push(line(X0, Y0, X0, Y1, 'class="axis"'), line(X0, Y0, X1, Y0, 'class="axis"'));
      out.push(text("lab", 8, 36, vi ? "số nguyên tử" : "number of atoms", "start"), text("lab", (X0 + X1) / 2, 260, vi ? "thời gian, giờ" : "time, hours"));
      [[MOTHER, vi ? "mẹ" : "mothers", ""], [CHILD, vi ? "con" : "daughters", ""], [GREY, vi ? "nguyên tử bền" : "stable atoms", 'stroke-dasharray="4 3" ']].forEach(function (q, i) {
        x = 60 + 110 * i;
        out.push(line(x, 12, x + 22, 12, 'stroke-width="2.6" ' + q[2] + ink("stroke", q[0])), text("lab", x + 28, 16, q[1], "start"));
      });
      out.push('<path fill="none" stroke-width="2.2" stroke-dasharray="4 3" ' + ink("stroke", GREY) + ' d="' + curve(function (h) { return 1000 - mothers(v, h) - daughters(v, h); }) + '"/>');
      out.push('<path fill="none" stroke-width="2.6" ' + ink("stroke", MOTHER) + ' d="' + curve(function (h) { return mothers(v, h); }) + '"/>');
      out.push('<path fill="none" stroke-width="2.6" ' + ink("stroke", CHILD) + ' d="' + curve(function (h) { return daughters(v, h); }) + '"/>');
      out.push(line(px(m.top), Y0, px(m.top), py(m.high), 'stroke-dasharray="4 4" ' + ink("stroke", CHILD)));
      out.push('<circle r="5" ' + ink("fill", CHILD) + ' cx="' + px(m.top).toFixed(1) + '" cy="' + py(m.high).toFixed(1) + '"/>');
      return out.join("");
    },
  };
})());
