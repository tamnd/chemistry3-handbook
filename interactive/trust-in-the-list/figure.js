/* A2, chapter 13: the chance for suspect A as the trust in the list times the share of the program; see figure.yaml. The still
   picture is figs/A2/a2-13-list-slider.py. */
chbFigure("trust-in-the-list", (function () {
  var W = 400, H = 240, X0 = 46, X1 = 338, TOP = 30, FOOT = 188;
  var SAYS = [[99, "#0F6868", "best"], [90, "#C2410C", "middle"], [60, "#57534E", "last"]];
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function line(c, x0, y0, x1, y1) {
    return '<line class="' + c + '" x1="' + x0.toFixed(2) + '" y1="' + y0.toFixed(2) + '" x2="' + x1.toFixed(2) + '" y2="' + y1.toFixed(2) + '"/>';
  }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 82%, var(--ink, #1a1a1a))"'; }
  function X(s) { return X0 + (X1 - X0) * s / 100; }
  function Y(p) { return FOOT - (FOOT - TOP) * p / 100; }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "trust" },
    model: function (v) {
      var best = v.trust * 99 / 100;
      return { best: best, middle: v.trust * 90 / 100, last: v.trust * 60 / 100, say: best >= 95 ? "one" : (v.trust >= 50 ? "none" : "low") };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      [0, 20, 40, 60, 80, 100].forEach(function (k) {
        out.push(line("grid", X0, Y(k), X1, Y(k)) + text("num", X0 - 6, Y(k) + 3.5, k, "end") + text("num", X(k), FOOT + 15, k));
      });
      out.push(line("axis", X0, FOOT, X1, FOOT) + line("axis", X0, FOOT, X0, TOP - 4));
      out.push(line("dash", X0, Y(95), X1, Y(95)));
      out.push(line("dash", X(v.trust), FOOT, X(v.trust), TOP));
      SAYS.forEach(function (s, k) {
        out.push('<line stroke-width="2.4" ' + ink("stroke", s[1]) + ' x1="' + X0 + '" y1="' + FOOT + '" x2="' + X1 + '" y2="' + t.f2(Y(s[0])) + '"/>');
        out.push(text("lab", X1 + 7, Y(s[0]) + (k === 0 ? 1 : 8), s[0] + " %", "start"));
        out.push('<circle cx="' + t.f2(X(v.trust)) + '" cy="' + t.f2(Y(m[s[2]])) + '" r="5.5" ' + ink("fill", s[1]) + "/>");
      });
      out.push(text("lab", 6, 16, vi ? "khả năng của A, %" : "chance for A, in %", "start"));
      out.push(text("lab", (X0 + X1) / 2, FOOT + 34, vi ? "niềm tin vào danh sách, %" : "trust in the list, in %"));
      return out.join("");
    }
  };
})());
