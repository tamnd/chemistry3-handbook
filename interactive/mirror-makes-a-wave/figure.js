/* P5, chapter 12: a mirror moves, two halves of the light meet, and the detector writes a wave. */
chbFigure("mirror-makes-a-wave", (function () {
  var BLUE = "#1D4ED8", GREEN = "#0F766E", ORANGE = "#C2410C", GREY = "#6B7280", MID = 120;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function line(x1, y1, x2, y2, hex, wide, dash) { return '<line x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '" stroke-width="' + wide + '"' + (dash ? ' stroke-dasharray="4 3"' : "") + " " + ink("stroke", hex) + "/>"; }
  function words(x, y, s, side, bold) { return '<text class="lab" style="font-size:12px' + (bold ? ";font-weight:bold" : "") + '" text-anchor="' + side + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '">' + s + "</text>"; }
  function path(points, hex, wide, dash) { return '<path fill="none" d="M' + points.map(function (q) { return q[0].toFixed(1) + " " + q[1].toFixed(1); }).join("L") + '" stroke-width="' + wide + '"' + (dash ? ' stroke-dasharray="4 3"' : "") + " " + ink("stroke", hex) + "/>"; }
  function say(v, digits, vi) { var s = v.toFixed(digits); return vi ? s.replace(".", ",") : s; }
  return {
    view: "0 0 540 290",
    model: function (v) {
      var waves = 2 * v.mirror * v.nu / 10000, b = 0.5 + 0.5 * Math.cos(2 * Math.PI * waves);
      return { ways: 2 * v.mirror, waves: waves, bright: b, say: b > 0.9 ? "bright" : b < 0.1 ? "dark" : "between" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="540" height="290"/>'], a = [], b = [], s = [], k, u, x = 92 + 9 * v.mirror;
      function px(u) { return 178 + 150 * u / 10; }
      function sx(u) { return 362 + 160 * u / 10; }
      function sy(h) { return 200 - 150 * h; }
      for (k = 0; k <= 200; k++) {
        u = k / 20;
        a.push([px(u), MID - 46 * Math.cos(2 * Math.PI * v.nu * u / 10000)]);
        b.push([px(u), MID - 46 * Math.cos(2 * Math.PI * v.nu * (u - m.ways) / 10000)]);
        s.push([sx(u), sy(0.5 + 0.5 * Math.cos(2 * Math.PI * v.nu * u / 10000))]);
      }
      out.push(words(14, 24, vi ? "gương" : "the mirror", "start", true), words(178, 24, vi ? "hai nửa ánh sáng" : "the two halves", "start", true), words(362, 24, vi ? "tín hiệu" : "the signal", "start", true));
      out.push(line(92, 60, 92, 180, GREY, 1.2, true), line(x + 3, 70, x + 3, 170, GREY, 6));
      out.push(line(16, 112, x, 112, GREEN, 2), line(16, 128, x, 128, GREEN, 2));
      out.push('<path d="M' + x.toFixed(1) + ' 112l-9 -5v10z" ' + ink("fill", GREEN) + '/><path d="M16 128l9 -5v10z" ' + ink("fill", GREEN) + "/>");
      out.push(words(14, 222, (vi ? "gương đã đi " : "moved by ") + say(v.mirror, 2, vi) + " µm", "start"));
      out.push(path(a, BLUE, 2.6), path(b, GREEN, 2, true));
      out.push(words(178, 222, (vi ? "lệch nhau " : "apart by ") + say(m.waves, 2, vi) + (vi ? " sóng" : " waves"), "start"));
      out.push(line(362, 200, 526, 200, GREY, 1.4), line(362, 200, 362, 44, GREY, 1.4), path(s, "#374151", 1.8));
      for (k = 0; k <= 2; k++) { out.push(line(sx(5 * k), 200, sx(5 * k), 205, GREY, 1.2), words(sx(5 * k), 219, String(5 * k), "middle")); }
      out.push(words(526, 240, vi ? "hiệu hai quãng đường, µm" : "difference of the ways, µm", "end"));
      out.push('<circle r="6" cx="' + sx(m.ways).toFixed(1) + '" cy="' + sy(m.bright).toFixed(1) + '" ' + ink("fill", ORANGE) + "/>");
      out.push(words(14, 270, (vi ? "độ sáng ở đầu dò: " : "brightness at the detector: ") + say(m.bright, 2, vi), "start", true));
      return out.join("");
    }
  };
})());
