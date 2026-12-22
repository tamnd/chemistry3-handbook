/* F2, chapter 4: how much of a mass by difference the step of the display hides; see figure.yaml. Both axes are
   logarithmic. The colours are those of the chapter (figs/F2/_f2_04.py), mixed with the ink of the page. */
chbFigure("step-and-mass", (function () {
  var W = 400, H = 232, X0 = 44, X1 = 380, Y0 = 194, Y1 = 26, PUSH = "#B3471B", WATER = "#3B78A8";

  function X(g) { return X0 + (X1 - X0) * Math.log10(g) / 2; }
  function Y(p) { return Y0 - (Y0 - Y1) * (Math.log10(p) + 3) / 5; }        // from 0.001 to 100 percent
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function share(g, k) { return 100 * Math.pow(10, -k) / Math.sqrt(6) / g; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = share(v.mass, v.after), d = Math.pow(10, -v.after);
      return { step: d, hides: d / Math.sqrt(6), share: p, say: p > 1 ? "coarse" : "fine" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", k;
      [0.001, 0.01, 0.1, 1, 10, 100].forEach(function (p) {
        out.push('<line class="grid" x1="' + X0 + '" y1="' + t.f2(Y(p)) + '" x2="' + X1 + '" y2="' + t.f2(Y(p)) + '"/>');
        out.push(text("num", X0 - 6, Y(p) + 3.5, t.num(p, p < 1 ? Math.round(-Math.log10(p)) : 0), "end"));
      });
      [1, 2, 5, 10, 20, 50, 100].forEach(function (g) {
        out.push('<line class="tick" x1="' + t.f2(X(g)) + '" y1="' + Y0 + '" x2="' + t.f2(X(g)) + '" y2="' + (Y0 + 4) + '"/>');
        out.push(text("num", X(g), Y0 + 15, g));
      });
      out.push('<path class="axis" d="M' + X0 + " " + Y1 + "V" + Y0 + "H" + X1 + '"/>');
      out.push('<line stroke-width="1.2" stroke-dasharray="4 3" style="' + ink("stroke", PUSH) + '" x1="' + X0 + '" y1="' + t.f2(Y(1)) + '" x2="' + X1 + '" y2="' + t.f2(Y(1)) + '"/>');
      for (k = 0; k < 3; k++) {
        out.push('<line stroke-width="' + (k === v.after ? 2.2 : 1) + '" style="' + ink("stroke", WATER) + ";stroke-opacity:" + (k === v.after ? 1 : 0.45) + '" x1="' + X0 +
          '" y1="' + t.f2(Y(share(1, k))) + '" x2="' + X1 + '" y2="' + t.f2(Y(share(100, k))) + '"/>');
        out.push(text("num", X(1.25), Y(share(1.25, k)) - 7, (vi ? "vạch " : "step ") + t.num(Math.pow(10, -k), k) + " g", "start"));
      }
      out.push('<path class="ref" d="M' + t.f2(X(v.mass)) + " " + Y0 + "V" + t.f2(Y(m.share)) + '"/>');
      out.push('<circle r="4.4" style="' + ink("fill", m.say === "coarse" ? PUSH : WATER) + '" cx="' + t.f2(X(v.mass)) + '" cy="' + t.f2(Y(m.share)) + '"/>');
      out.push(text("lab", X0 - 30, 14, vi ? "phần bị che mất, theo %" : "share that is hidden, in %", "start"));
      out.push(text("lab", X1, Y0 + 31, vi ? "khối lượng, g" : "mass, g", "end"));
      return out.join("");
    },
  };
})());
