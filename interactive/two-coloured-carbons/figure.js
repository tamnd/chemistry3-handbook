/* B2, chapter 7: where one atom of an acetyl group is after some turns of the citric acid cycle. The row is oxaloacetate, places 1 to 4 with the C=O at 2;
   one turn makes 3, 2, M, C of it, and the two like ends of succinate turn this row round or not. The rule is that of `turn` in figs/B2/_b2_07.py. */
chbFigure("two-coloured-carbons", (function () {
  var W = 420, H = 250, RED = "#BE123C", BLUE = "#1D4ED8", X0 = 78, DX = 76, Y = 74, R = 26;

  function once(row, m, c, keep) {
    var a = [row[2], row[1], m, c];
    return a.map(function (s, k) { return keep * s + (1 - keep) * a[3 - k]; });
  }
  function run(v) {
    var keep = v.ends === 1 ? 0.5 : v.ends === 2 ? 1 : 0, row = [0, 0, 0, 0], left = [1], i;
    for (i = 1; i <= v.turns; i++) {
      row = once(row, i === 1 && v.atom === 1 ? 1 : 0, i === 1 && v.atom === 2 ? 1 : 0, keep);
      left.push(row[0] + row[1] + row[2] + row[3]);
    }
    return { row: row, left: left };
  }
  function pie(x, y, s, ink, t) {
    var a = 2 * Math.PI * s, o = '<circle cx="' + x + '" cy="' + y + '" r="' + R + '" fill="' + (s > 0.999 ? ink : "#fff") + '" stroke="#1F2937" stroke-width="1.6"/>';
    if (s > 0.0001 && s <= 0.999) o += '<path fill="' + ink + '" d="M' + x + " " + y + "V" + (y - R) + "A" + R + " " + R + " 0 " + (s > 0.5 ? 1 : 0) + " 1 " + t.f2(x + R * Math.sin(a)) + " " + t.f2(y - R * Math.cos(a)) + 'Z"/>';
    return o;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = run(v), n = r.left.length - 1, left = 100 * r.left[n];
      return { left: left, inner: 100 * (r.row[1] + r.row[2]), now: 100 * (r.left[n - 1] - r.left[n]),
        say: v.turns === 1 ? "one" : left < 0.0001 ? "gone" : v.ends !== 1 ? "told" : v.atom === 1 && v.turns === 2 ? "still" : "half" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", r = run(v), ink = v.atom === 1 ? RED : BLUE, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, x, h;
      function text(c, x, y, s, a) { out.push('<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="' + (a || "middle") + '">' + s + "</text>"); }
      text("lab", X0 + 1.5 * DX, 22, (vi ? "oxaloacetate sau vòng " : "oxaloacetate after turn ") + v.turns);
      out.push('<path stroke="#1F2937" stroke-width="2" d="M' + X0 + " " + Y + "h" + 3 * DX + '"/>');
      for (k = 0; k < 4; k++) { out.push(pie(X0 + k * DX, Y, r.row[k], ink, t)); text("num", X0 + k * DX, Y + 44, String(k + 1)); }
      text("lab", X0 + DX, Y + 60, "C=O");
      text("lab", 362, Y - 4, "CO₂");
      text("lab", 362, Y + 14, t.num(m.now, 1) + " %");
      out.push('<path fill="none" stroke="' + ink + '" stroke-width="1.4" d="M332 ' + Y + 'h8"/>');
      for (k = 0; k <= 8; k++) {
        x = 60 + 36 * k; h = k < r.left.length ? 62 * r.left[k] : 0;
        if (h > 0.05) out.push('<rect x="' + (x - 11) + '" y="' + t.f2(218 - h) + '" width="22" height="' + t.f2(h) + '" fill="' + ink + '" fill-opacity="' + (k === v.turns ? 1 : 0.4) + '"/>');
        text("num", x, 234, String(k));
      }
      out.push('<path class="axis" d="M40 218H368"/>');
      text("lab", 376, 234, vi ? "vòng" : "turn", "start");
      text("num", 34, 160, "100 %", "end");
      return out.join("");
    },
  };
})());
