/* S15, chapter 9: drops in four vessels, and a ladder on which each step is ten times. The words are in figure.yaml. The still twin is
   figs/S15/s15-09-drop-in-the-bath.py. */
chbFigure("drop-in-the-bath", (function () {
  var W = 400, H = 214, WATER = "#2E7DB8", DOT = "#B45309", MARK = "#0F6868", DROP = 0.05;
  // The outline of each vessel, the water in it, and where the drops hang. The sizes are not to scale.
  var VESSELS = [
    { litres: 0.2, en: "a glass, 0.2", vi: "cốc, 0,2", wall: "M172 60L178 130H222L228 60", water: "M174.6 90L178 130H222L225.4 90Z" },
    { litres: 10, en: "a bucket, 10", vi: "xô, 10", wall: "M152 54L164 130H236L248 54", water: "M156 80L164 130H236L244 80Z" },
    { litres: 50, en: "a tub, 50", vi: "bồn tắm, 50", wall: "M110 66H116L132 130H268L284 66H290", water: "M121 86L132 130H268L279 86Z" },
    { litres: 50000, en: "a pool, 50,000", vi: "bể bơi, 50.000", wall: "M50 82H64V104L336 130V82H350", water: "M64 88V104L336 130V88Z" },
  ];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, col) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (col ? " " + ink("fill", col) : "") + '>' + s + "</text>";
  }
  function line(c, x1, y1, x2, y2) { return '<line class="' + c + '" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"/>'; }
  function rect(x, y, w, h, hex, tint) {
    return '<rect x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" width="' + w.toFixed(1) + '" height="' + h.toFixed(1) + '" rx="2" fill="' + hex + '" fill-opacity="' + tint + '" stroke-width="1" ' + ink("stroke", hex) + "/>";
  }
  function X(ppm) { return 40 + 40 * (Math.log(ppm) / Math.LN10 + 3); }   // from 0.001 to 100,000 ppm
  function drop(x, y) { return '<path ' + ink("fill", DOT) + ' d="M' + x + " " + y + "q-7 10 0 13q7 -3 0 -13z" + '"/>'; }
  function mark(p, vi) { return p === 1000 ? (vi ? "1.000" : "1,000") : p === 10000 ? (vi ? "10.000" : "10,000") : String(p).replace(".", vi ? "," : "."); }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var litres = VESSELS[v.vessel - 1].litres, part = v.drops * DROP / (1000 * litres), ppm = Math.round(1e9 * part) / 1000;
      return { ppm: ppm, colour: Math.round(100 * v.drops * DROP) / 100, say: v.vessel === 4 ? "pool" : ppm === 1 ? "one" : v.vessel === 1 ? "glass" : "some" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", s = VESSELS[v.vessel - 1], k, p, x = X(m.ppm);
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      for (k = 0; k < v.drops; k++) out.push(drop(200 + 13 * (k % 10 - (Math.min(v.drops, 10) - 1) / 2), k < 10 ? 26 : 8));
      out.push('<path fill="' + WATER + '" fill-opacity="0.3" d="' + s.water + '"/><path fill="none" stroke-width="2" ' + ink("stroke", "#6B7280") + ' d="' + s.wall + '"/>');
      out.push(text("lab", 14, 42, s[vi ? "vi" : "en"] + "\u00a0L", "start"));
      out.push(line("axis", 40, 180, 360, 180));
      for (k = 0; k <= 7; k++) {
        p = [0.001, 0.01, 0.1, 1, 10, 100, 1000, 10000][k];
        out.push(line("axis", X(p), 175, X(p), 185) + text("num", X(p), 199, mark(p, vi)));
      }
      out.push(text("num", 372, 199, "ppm", "start"));
      out.push('<path ' + ink("fill", MARK) + ' d="M' + x.toFixed(1) + " 176l-7 -13h14z" + '"/>');
      out.push(text("lab", x, 158, t.num(m.ppm, m.ppm >= 10 ? 0 : m.ppm >= 1 ? 0 : 3) + "\u00a0ppm", "middle", MARK));
      return out.join("");
    },
  };
})());
