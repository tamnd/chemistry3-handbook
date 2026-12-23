/* E1, chapter 9: the stone in one year of tea. The left bar is all the calcium carbonate in the water of a year; the right one is the
   30 percent that the example ex:scl-a-year lets fall out. A kettle beside them has a layer that grows with it. See figure.yaml. */
chbFigure("stone-calculator", (function () {
  var W = 400, H = 230, FLOOR = 192, TOP = 28, MAX = 730, BLUE = "#0284C7", STONE = "#8A6D00", INK = "#5A6470";
  var WORDS = { en: ["in the water", "in the kettle", "one year"], vi: ["trong nước", "trong ấm", "một năm"] };

  function ink(kind, hex, part) { return kind + ":color-mix(in srgb, " + hex + " " + (part || 78) + "%, var(--" + (part ? "paper, #ffffff" : "ink, #1a1a1a") + "))"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var water = v.hard * v.litres * 365 / 1000, kettle = 0.3 * water;
      return { water: water, kettle: kettle, say: v.hard === 0 ? "none" : kettle < 20 ? "little" : kettle <= 60 ? "crust" : "rock" };
    },
    draw: function (v, m, t) {
      var words = WORDS[t.lang] || WORDS.en, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, y;
      /* The scale changes in three steps, so that a small amount is still seen; the marks at the left say which one is in use. */
      var most = m.water <= 60 ? 60 : m.water <= 240 ? 240 : MAX, step = most === 60 ? 20 : most === 240 ? 80 : 200;
      function up(g) { return FLOOR - (FLOOR - TOP) * g / most; }
      for (k = 0; k <= most; k += step) {
        y = up(k);
        out.push('<line x1="44" x2="215" y1="' + y + '" y2="' + y + '" stroke-width="' + (k ? 0.6 : 1.6) + '" style="' + ink("stroke", INK) + '"/>');
        out.push('<text class="lab" x="39" y="' + (y + 4) + '" text-anchor="end">' + k + " g</text>");
      }
      [[m.water, BLUE, 62, 0], [m.kettle, STONE, 142, 1]].forEach(function (b) {
        y = up(b[0]);
        out.push('<rect x="' + b[2] + '" y="' + y + '" width="56" height="' + (FLOOR - y) + '" stroke-width="1.4" style="' + ink("fill", b[1], b[3] ? 55 : 25) + ";" + ink("stroke", b[1]) + '"/>');
        out.push('<text class="lab" x="' + (b[2] + 28) + '" y="' + (y - 6) + '" text-anchor="middle">' + Math.round(b[0]) + " g</text>");
        out.push('<text class="lab" x="' + (b[2] + 28) + '" y="' + (FLOOR + 17) + '" text-anchor="middle">' + words[b[3]] + "</text>");
      });
      /* The kettle: the layer is drawn 20 times as thick as it is. Its floor of 177 square centimetres is that of the example. */
      var layer = Math.min(92, m.kettle / 2.71 / 177 * 10 * 20);
      out.push('<path d="M252 70 L244 ' + FLOOR + ' H364 L356 70 Z" stroke-width="2" style="' + ink("fill", BLUE, 12) + ";" + ink("stroke", INK) + '"/>');
      if (layer > 0) out.push('<rect x="250" y="' + (FLOOR - 2 - layer) + '" width="108" height="' + layer + '" style="' + ink("fill", STONE, 60) + '"/>');
      out.push('<path d="M272 70 Q304 22 336 70" fill="none" stroke-width="5" style="' + ink("stroke", INK) + '"/>');
      out.push('<path d="M357 88 L384 74" fill="none" stroke-width="5" style="' + ink("stroke", INK) + '"/>');
      out.push('<text class="lab" x="304" y="' + (FLOOR + 17) + '" text-anchor="middle">' + words[2] + "</text>");
      return out.join("");
    },
  };
})());
