/* T4, chapter 5: a hundred nitrogen atoms of an average person, year by year; see figure.yaml. */
chbFigure("ost-half-of-your-nitrogen", (function () {
  var W = 440, H = 290, WORKS = "#1D4ED8", OLD = "#5C6470", FOOT = 246, TOP = 46;
  var PEOPLE = [1.627, 1.767, 1.895, 2.072, 2.292, 2.493, 3.015, 3.695, 4.448, 5.328, 6.172, 7.022, 7.887], FED = [0.0, 0.009, 0.052, 0.104, 0.16, 0.199, 0.392, 0.887, 1.334, 2.131, 2.716, 3.37, 3.786];
  function text(x, y, s, side, look) { return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (side || "middle") + '"' + (look ? ' style="' + look + '"' : "") + ">" + s + "</text>"; }
  function box(x, y, w, h, ink, look) { return '<rect x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" width="' + w.toFixed(1) + '" height="' + h.toFixed(1) + '" fill="' + ink + '" ' + (look || "") + "/>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { var i = Math.round((v.year - 1900) / 10), s = 100 * FED[i] / PEOPLE[i]; return { works: s, people: PEOPLE[i], without: PEOPLE[i] - FED[i], say: s < 0.5 ? "none" : s < 30 ? "few" : "half" }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', i, x, y, many = Math.round(m.works), p, now;
      out += text(8, 20, vi ? "100 nguyên tử nitơ của một người" : "100 nitrogen atoms of a person", "start");
      out += '<path class="grid" fill="none" d="M20 50';
      for (i = 0; i < 10; i++) out += "H" + (i % 2 ? 20 : 200) + (i < 9 ? "v20" : "");
      out += '"/>';
      for (i = 0; i < 100; i++) {
        x = 20 + 20 * (i % 10); y = 50 + 20 * Math.floor(i / 10); now = (i * 37 + 11) % 100 < many;
        out += '<circle cx="' + x + '" cy="' + y + '" r="6.5" style="fill:' + (now ? WORKS : "var(--bg, #fff)") + ";stroke:" + (now ? WORKS : OLD) + ';stroke-width:1.3"/>';
      }
      out += '<circle cx="20" cy="258" r="6" style="fill:' + WORKS + '"/>' + text(32, 262, vi ? "từ nhà máy" : "from a works", "start") + '<circle cx="118" cy="258" r="6" style="fill:none;stroke:' + OLD + '"/>' + text(130, 262, vi ? "theo đường cũ" : "the old ways", "start");
      out += text(432, 20, vi ? "tỉ người" : "thousand million people", "end");
      [0, 2, 4, 6, 8].forEach(function (q) { y = FOOT - (FOOT - TOP) * q / 8; out += '<line class="grid" x1="252" y1="' + y + '" x2="432" y2="' + y + '"/>' + text(246, y + 4, String(q), "end"); });
      for (i = 0; i < 13; i++) {
        x = 254 + 13.7 * i; p = (FOOT - TOP) / 8; now = 10 * i + 1900 === v.year;
        out += box(x, FOOT - p * PEOPLE[i], 11, p * FED[i], WORKS, 'fill-opacity="' + (now ? 1 : 0.35) + '"') + box(x, FOOT - p * (PEOPLE[i] - FED[i]), 11, p * (PEOPLE[i] - FED[i]), OLD, 'fill-opacity="' + (now ? 0.8 : 0.25) + '"');
        if (i % 4 === 0) out += text(x + 5.5, FOOT + 16, String(1900 + 10 * i));
      }
      return out;
    },
  };
})());
