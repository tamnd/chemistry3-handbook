/* S15, chapter 10: one mole of a gas under a lid that can move, at 1 bar; see figure.yaml. */
chbFigure("warm-the-litre", (function () {
  var W = 440, H = 270, MARK = "#0F6868", R = 8.31446261815324, DOTS = 9, LEVEL = 226, X0 = 120, X1 = 250, K = 6.6;
  function litres(c) { return R * (c + 273.15) / 1e5 * 1000; }
  function mix(hex, part) { return "color-mix(in srgb, " + hex + " " + part + "%, var(--ink, #1a1a1a))"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var m = litres(v.celsius);
      return { litres: m, more: m - litres(0), say: v.celsius === 0 ? "cold" : v.celsius === 25 ? "table" : v.celsius < 25 ? "cool" : "warm" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', edge = ' style="stroke:var(--ink, #1a1a1a)"';
      var top = LEVEL - K * m.litres, first = LEVEL - K * litres(0), i, x, y, q;
      function word(x, y, words, where, more) { out += '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + where + '"' + (more || "") + ">" + words + "</text>"; }
      out += '<rect x="' + X0 + '" y="' + top + '" width="' + (X1 - X0) + '" height="' + (LEVEL - top) + '" fill="#E3EDF0"/>';
      for (i = 0; i < DOTS; i += 1) {
        x = X0 + 24 + (i % 3) * 41 + (i % 2) * 7; q = (Math.floor(i / 3) + 0.5 + 0.13 * ((i * 2) % 3 - 1)) / 3; y = LEVEL - q * (LEVEL - top);
        out += '<g stroke="#1a1a1a" stroke-width="0.9" fill="#7D97DE"><circle cx="' + (x - 4) + '" cy="' + y.toFixed(1) + '" r="6"/><circle cx="' + (x + 4) + '" cy="' + y.toFixed(1) + '" r="6"/></g>';
      }
      out += '<path d="M' + X0 + " 24V" + LEVEL + "H" + X1 + 'V24" fill="none" stroke-width="2"' + edge + "/>";
      out += '<rect x="' + (X0 + 2) + '" y="' + (top - 9) + '" width="' + (X1 - X0 - 4) + '" height="9" fill="#8D9097" stroke="#1a1a1a" stroke-width="0.9"/>';
      out += '<path d="M' + (X0 - 14) + " " + first + "H" + (X1 + 14) + '" fill="none" stroke="' + MARK + '" stroke-width="1.4" stroke-dasharray="5 4"/>';
      word(X1 + 18, first + 5, "0 °C", "start");
      out += '<rect x="352" y="40" width="14" height="164" rx="7" fill="#ffffff" stroke="#1a1a1a" stroke-width="1.2"/><circle cx="359" cy="212" r="12" fill="#C2410C" stroke="#1a1a1a" stroke-width="1.2"/>';
      y = 196 - 3.6 * v.celsius;
      out += '<rect x="355" y="' + y + '" width="8" height="' + (206 - y) + '" fill="#C2410C"/>';
      word(374, y + 5, v.celsius + " °C", "start");
      word((X0 + X1) / 2, 254, t.num(m.litres, 1) + " L", "middle", ' font-size="16" style="fill:' + mix(MARK, 78) + '"');
      word(56, 130, vi ? "1 mol khí" : "1 mol of gas", "middle");
      word(56, 150, "1 bar", "middle");
      return out;
    },
  };
})());
