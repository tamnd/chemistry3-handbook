/* F3, chapter 3: five readings as weights on a ruler that balances at their mean. The readings are in thousandths of a
   percent (Youden 1984, Table 6, bar 5); see figure.yaml. The colours are those of the chapter (figs/F3/_f3_03.py),
   mixed with the ink of the page so that they are light on a dark page. */
chbFigure("balance-point", (function () {
  var W = 400, H = 150, READ = "#4C7391", MEAN = "#B3471B";
  var FIXED = [66, 68, 69, 71], LOW = 63, HIGH = 84, X0 = 12, X1 = 388, TOP = 84, THICK = 10, BOX = 17;

  function X(v) { return X0 + (X1 - X0) * (v - LOW) / (HIGH - LOW); }
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function weight(v, level, moved) {
    return '<rect x="' + (X(v) - BOX / 2).toFixed(2) + '" y="' + (TOP - BOX * (level + 1)).toFixed(2) + '" width="' + BOX + '" height="' + (BOX - 1) +
      '" rx="2" stroke-width="' + (moved ? 1.8 : 1) + '" style="' + ink("stroke", READ) + ";" + ink("fill", READ) + ";fill-opacity:" + (moved ? 0.08 : 0.45) + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var sum = v.x, far = Math.abs(v.x - 71);
      FIXED.forEach(function (r) { sum += r; });
      return { reading: v.x / 1000, mean: sum / 5 / 1000, far: far, fifth: far / 5, say: v.x === 71 ? "start" : v.x > 71 ? "right" : "left" };
    },
    draw: function (v, m, t) {
      var out = [], k, x = X(1000 * m.mean), y = TOP + THICK, side = 1000 * m.mean < 74 ? 1 : -1;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push('<rect class="ground" x="' + t.f2(X(63.4)) + '" y="' + TOP + '" width="' + t.f2(X(83.6) - X(63.4)) + '" height="' + THICK + '"/>');
      for (k = 64; k <= 83; k++) {
        out.push('<line class="tick" x1="' + t.f2(X(k)) + '" y1="' + TOP + '" x2="' + t.f2(X(k)) + '" y2="' + (TOP + (k % 4 ? 4 : 8)) + '"/>');
        if (k % 4 === 0) out.push(text("num", X(k), y + 32, t.num(k / 1000, 3)));
      }
      FIXED.forEach(function (r) { out.push(weight(r, 0, false)); });
      out.push(weight(v.x, FIXED.indexOf(v.x) < 0 ? 0 : 1, true));
      if (v.x !== 71) {
        out.push('<line class="ref" x1="' + t.f2(X(71)) + '" y1="34" x2="' + t.f2(X(v.x)) + '" y2="34"/>');
        out.push(text("lab", (X(71) + X(v.x)) / 2, 28, t.num(m.far / 1000, 3)));
      }
      out.push('<polygon style="' + ink("fill", MEAN) + '" points="' + t.f2(x) + "," + y + " " + t.f2(x - 9) + "," + (y + 16) + " " + t.f2(x + 9) + "," + (y + 16) + '"/>');
      out.push(text("lab", x + side * 14, y + 14, (t.lang === "vi" ? "trung bình " : "mean ") + t.num(m.mean, 4), side > 0 ? "start" : "end"));
      return out.join("");
    },
  };
})());
