/* E1, chapter 1: the soap that hard water takes, for a hardness and a volume. The numbers are in figure.yaml. The still twin
   is figs/E1/e1-01-soap-lost-in-a-basin.py. */
chbFigure("hardness-chooser", (function () {
  var W = 420, H = 190, METAL = "#86198F", SOAP = 306.47, CARBONATE = 100.09, X0 = 20, X1 = 400;
  var CLASSES = [[0, "soft", "mềm"], [100, "", ""], [150, "", ""], [200, "hard", "cứng"], [300, "very hard", "rất cứng"], [400, "", ""]];

  function X(h) { return X0 + (X1 - X0) * h / 400; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var g = 2 * v.hard * v.litres / 1000 / CARBONATE * SOAP;
      return { soap: g, bars: g / 100, say: g === 0 ? "none" : g < 10 ? "little" : "much" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", k, a, b, x, part;
      // the scale of hardness, with its classes
      for (k = 0; k < 5; k++) {
        a = X(CLASSES[k][0]); b = X(CLASSES[k + 1][0]);
        out.push('<rect x="' + a.toFixed(1) + '" y="30" width="' + (b - a).toFixed(1) + '" height="26" fill="' + METAL + '" fill-opacity="' + (0.07 + 0.11 * k).toFixed(2) + '" stroke="' + METAL + '" stroke-width="0.8"/>');
        out.push(text("lab", (a + b) / 2, 47, CLASSES[k][vi ? 2 : 1]));
        out.push(text("num", a, 70, CLASSES[k][0]));
      }
      x = X(v.hard);
      out.push('<path class="dot-a" d="M' + x.toFixed(1) + ',30 l-6,-11 h12 z"/>');
      out.push(text("lab", X0, 14, vi ? "độ cứng, mg/L" : "hardness, mg/L", "start"));
      // the lost soap in bars of 100 g: four places, and what is over goes into words
      for (k = 0; k < 4; k++) {
        a = X0 + 96 * k;
        part = Math.max(0, Math.min(1, m.bars - k));
        out.push('<rect x="' + a + '" y="100" width="84" height="44" rx="9" fill="none" class="axis" stroke-width="1"/>');
        if (part > 0) out.push('<rect x="' + a + '" y="100" width="' + (84 * part).toFixed(1) + '" height="44" rx="' + Math.min(9, 42 * part).toFixed(1) + '" fill="#8A857A" fill-opacity="0.75"/>');
      }
      out.push(text("lab", X0, 166, (vi ? "xà phòng thành cặn: " : "soap that turns to scum: ") + t.num(m.soap, 1) + " g" + (vi ? ", mỗi khung là một bánh 100 g" : ", and each frame is a bar of 100 g"), "start"));
      return out.join("");
    },
  };
})());
