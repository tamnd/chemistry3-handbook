/* O2, chapter 2: the share of the hydrate against the constant of the balance with water. The left half has the curve with the point,
   and the right half has one hundred molecules, full for a hydrate and open for a molecule with C=O. */
chbFigure("share-of-hydrate", (function () {
  var RT = 8.314462618 * 298.15 / 1000, TEAL = "#0F6B66", X0 = 42, X1 = 292, Y0 = 212, Y1 = 32;
  function ink(kind, hex, more) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + " 76%, var(--ink, #1a1a1a))" + (more ? ";" + more : "") + '"'; }
  function part(l) { var k = Math.pow(10, l); return k / (1 + k); }
  function X(l) { return X0 + (X1 - X0) * (l + 4) / 8; }
  function Y(s) { return Y0 - (Y0 - Y1) * s; }

  return {
    view: "0 0 540 252",
    model: function (v) {
      var l = v.lg;
      return { k: Math.pow(10, l), share: 100 * part(l), dg: -RT * Math.LN10 * l || 0,
        say: l < -2 ? "none" : l < -0.45 ? "some" : l <= 0.45 ? "half" : l <= 2 ? "most" : "all" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="540" height="252"/>'], i, l, path = [];
      function text(x, y, words, side) { out.push('<text class="lab" style="font-size:12px" text-anchor="' + side + '" x="' + t.f2(x) + '" y="' + t.f2(y) + '">' + words + "</text>"); }
      function line(x, y, x2, y2, faint) { out.push('<line class="line" style="stroke-width:1"' + (faint ? ' opacity="0.25"' : "") + ' x1="' + t.f2(x) + '" y1="' + t.f2(y) + '" x2="' + t.f2(x2) + '" y2="' + t.f2(y2) + '"/>'); }
      [0, 0.25, 0.5, 0.75, 1].forEach(function (s) { line(X0, Y(s), X1, Y(s), s > 0); text(X0 - 6, Y(s) + 4, String(100 * s), "end"); });
      text(X0 - 6, Y(1) - 14, "%", "end");
      for (l = -4; l <= 4; l += 2) { line(X(l), Y0, X(l), Y0 + 5); text(X(l), Y0 + 20, l ? '10<tspan dy="-5" font-size="9">' + (l < 0 ? "\u2212" : "") + Math.abs(l) + "</tspan>" : "1", "middle"); }
      for (i = 0; i <= 80; i++) path.push(t.f2(X(-4 + i / 10)) + "," + t.f2(Y(part(-4 + i / 10))));
      out.push('<polyline points="' + path.join(" ") + '" fill="none" stroke-width="2.2" ' + ink("stroke", TEAL) + "/>");
      line(X(v.lg), Y0, X(v.lg), Y(part(v.lg)), true);
      out.push('<circle cx="' + t.f2(X(v.lg)) + '" cy="' + t.f2(Y(part(v.lg))) + '" r="6" ' + ink("fill", TEAL) + "/>");
      var n = Math.round(100 * part(v.lg));
      for (i = 0; i < 100; i++) {
        out.push('<circle cx="' + (334 + 20 * (i % 10)) + '" cy="' + (212 - 20 * Math.floor(i / 10)) + '" r="6.5" stroke-width="1.5" ' +
          (i < n ? ink("fill", TEAL) : 'fill="none" ' + ink("stroke", "#4B5563")) + "/>");
      }
      return out.join("");
    }
  };
})());
