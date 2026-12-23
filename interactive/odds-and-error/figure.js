/* A2, chapter 13: the odds of two suspects against the error of the computed shifts; see figure.yaml. The still picture is
   figs/A2/a2-13-error-slider.py. */
chbFigure("odds-and-error", (function () {
  var W = 400, H = 250, X0 = 62, X1 = 384, TOP = 28, FOOT = 158, A = "#0F6868", B = "#C2410C", D = (129.60 - 15.55) / 2;
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function line(c, x0, y0, x1, y1) {
    return '<line class="' + c + '" x1="' + x0.toFixed(2) + '" y1="' + y0.toFixed(2) + '" x2="' + x1.toFixed(2) + '" y2="' + y1.toFixed(2) + '"/>';
  }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 82%, var(--ink, #1a1a1a))"'; }
  function X(s) { return X0 + (X1 - X0) * (s - 1) / 9; }
  function Y(p) { return FOOT - (FOOT - TOP) * p / 11.5; }
  function power(s) { return D / (s * s) / Math.LN10; }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "sigma" },
    model: function (v) {
      var share = 100 / (1 + Math.exp(-D / (v.sigma * v.sigma)));
      return { power: power(v.sigma), share: share, say: share >= 99.9 ? "far" : (share >= 95 ? "lead" : "open") };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], p, s, way = [], cut;
      [0, 3, 6, 9].forEach(function (k) {
        out.push(line("grid", X0, Y(k), X1, Y(k)));
        out.push('<text class="num" text-anchor="end" x="' + (X0 - 6) + '" y="' + (Y(k) + 3.5).toFixed(1) + '">' + (k ? '10<tspan dy="-5" font-size="8">' + k + "</tspan>" : "1") + "</text>");
      });
      out.push(line("axis", X0, FOOT, X1, FOOT) + line("axis", X0, FOOT, X0, TOP - 4));
      for (s = 2; s <= 10; s += 2) out.push(text("num", X(s), FOOT + 15, s));
      for (s = 2; s <= 10.001; s += 0.05) way.push(X(s).toFixed(1) + " " + Y(power(s)).toFixed(1));
      out.push('<path fill="none" stroke-width="2.4" ' + ink("stroke", A) + ' d="M' + way.join("L") + '"/>');
      p = m.power;
      out.push(line("dash", X(v.sigma), FOOT, X(v.sigma), Y(p)));
      out.push('<circle cx="' + t.f2(X(v.sigma)) + '" cy="' + t.f2(Y(p)) + '" r="6" ' + ink("fill", A) + "/>");
      out.push(text("lab", 6, 16, vi ? "tỉ số khả năng của A so với B" : "odds of A against B", "start"));
      out.push(text("lab", (X0 + X1) / 2, FOOT + 32, vi ? "sai số, ppm" : "error, in ppm"));
      cut = X0 + (X1 - X0) * m.share / 100;
      out.push('<rect x="' + X0 + '" y="212" width="' + t.f2(cut - X0) + '" height="22" ' + ink("fill", A) + "/>");
      out.push('<rect x="' + t.f2(cut) + '" y="212" width="' + t.f2(X1 - cut) + '" height="22" ' + ink("fill", B) + "/>");
      out.push(text("lab", X0 - 10, 227, "A", "end"));
      out.push(text("lab", X1 + 5, 227, "B", "start"));
      return out.join("");
    }
  };
})());
