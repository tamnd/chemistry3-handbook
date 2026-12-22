/* S13, chapter 8: a forecast for germanium from its neighbours; see figure.yaml. The still picture is
   figs/S13/s13-08-guess-from-neighbours.py. */
chbFigure("guess-from-neighbours", (function () {
  var W = 400, H = 236, RED = "#BE123C", OWN = "#0F6868", TRUE = [72.63, 5.327];
  var CARD = { Si: [28.085, 2.33], Sn: [118.71, 7.287], Zn: [65.38, 7.137], Ga: [69.723, 5.907], As: [74.922, 5.78] };
  var SCALE = [{ lo: 70, hi: 75, step: 1, y: 128 }, { lo: 4, hi: 7, step: 1, y: 208 }];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 74%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, a) { return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="' + (a || "middle") + '">' + s + "</text>"; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var side = CARD[v.left === 1 ? "Zn" : "Ga"], w = v.w / 100;
      function of(i) { return (w * (CARD.Si[i] + CARD.Sn[i])) / 2 + ((1 - w) * (side[i] + CARD.As[i])) / 2; }
      var a = of(0), b = of(1), em = 100 * (a / TRUE[0] - 1), ed = 100 * (b / TRUE[1] - 1);
      return { mass: a, density: b, em: em, ed: ed, say: Math.abs(em) < 1 && Math.abs(ed) < 1 ? "close" : v.w === 50 ? "equal" : "other" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, k, x, s, val;
      function slip(x, y, name, share) {
        out.push('<rect x="' + (x - 24) + '" y="' + y + '" width="48" height="26" rx="3" fill="' + OWN + '" fill-opacity="' + t.f2(0.06 + 0.5 * share) + '" stroke-width="1.2" ' + ink("stroke", OWN) + "/>");
        out.push(text("lab", x, y + 18, name));
      }
      slip(200, 4, "Si", v.w / 100); slip(200, 64, "Sn", v.w / 100);
      slip(130, 34, v.left === 1 ? "Zn" : "Ga", 1 - v.w / 100); slip(270, 34, "As", 1 - v.w / 100);
      out.push('<rect x="176" y="34" width="48" height="26" rx="3" fill="none" stroke-width="1.6" stroke-dasharray="4 3" ' + ink("stroke", RED) + "/>");
      out.push(text("lab", 200, 52, "?"));
      for (i = 0; i < 2; i++) {
        s = SCALE[i]; val = i ? m.density : m.mass;
        function X(q) { return 120 + (250 * (q - s.lo)) / (s.hi - s.lo); }
        out.push('<line class="axis" x1="120" y1="' + s.y + '" x2="370" y2="' + s.y + '"/>');
        for (k = s.lo; k <= s.hi; k += s.step) {
          out.push('<line class="axis" x1="' + t.f2(X(k)) + '" y1="' + s.y + '" x2="' + t.f2(X(k)) + '" y2="' + (s.y + 4) + '"/>');
          out.push(text("num", t.f2(X(k)), s.y + 18, k));
        }
        out.push('<line x1="' + t.f2(X(TRUE[i])) + '" y1="' + (s.y - 22) + '" x2="' + t.f2(X(TRUE[i])) + '" y2="' + s.y + '" stroke-width="2" stroke-dasharray="4 2" ' + ink("stroke", RED) + "/>");
        x = X(val);
        out.push('<circle cx="' + t.f2(x) + '" cy="' + (s.y - 7) + '" r="5" ' + ink("fill", OWN) + "/>");
        out.push(text("num", t.f2(x + (val < TRUE[i] ? -9 : 9)), s.y - 3, t.num(val, i ? 2 : 1), val < TRUE[i] ? "end" : "start"));
        out.push(text("num", 8, s.y - 8, i ? (vi ? "Khối lượng riêng" : "Density") : (vi ? "Khối lượng" : "Mass"), "start"));
        if (i) out.push(text("num", 8, s.y + 8, "g/cm³", "start"));
      }
      return out.join("");
    },
  };
})());
