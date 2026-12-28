/* P10, chapter 14: one rain, three elements, and what decay leaves of each on its road; see figure.yaml. Still picture: figs/P10/p10-14-field.py. */
chbFigure("three-elements-three-roads", (function () {
  var W = 420, H = 270, YEAR = 365.25, DAYS = [0, 8, 30, 80, YEAR, 10 * YEAR, 30 * YEAR, 60 * YEAR, 100 * YEAR];
  var EN = ["the day of the rain", "after 8 days", "after 30 days", "after 80 days", "after 1 year", "after 10 years", "after 30 years", "after 60 years", "after 100 years"];
  var VI = ["ngày có mưa", "sau 8 ngày", "sau 30 ngày", "sau 80 ngày", "sau 1 năm", "sau 10 năm", "sau 30 năm", "sau 60 năm", "sau 100 năm"];
  var ROWS = [["iodine", "#7C3AED", "iodine-131", "iốt-131", "grass, milk, thyroid", "cỏ, sữa, tuyến giáp"], ["caesium", "#B45309", "caesium-137", "xesi-137", "clay or plant, muscle", "đất sét hoặc cây, cơ bắp"],
    ["strontium", "#1D4ED8", "strontium-90", "stronti-90", "soil, milk, bone", "đất, sữa, xương"]];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, a) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (a || "middle") + '">' + s + "</text>"; }
  function line(x1, y1, x2, y2, a) { return "<line " + a + ' x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"/>'; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var d = DAYS[v.time - 1], i = 100 * Math.pow(2, -d / 8.0252), c = 100 * Math.pow(2, -d / YEAR / 30.08), s = 100 * Math.pow(2, -d / YEAR / 28.91);
      return { iodine: i, caesium: c, strontium: s, say: i > 1 ? "all" : c > 70 ? "two" : "late" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], X = 24, L = 372;
      out.push(text("lab", W / 2, 22, (vi ? VI : EN)[v.time - 1]));
      ROWS.forEach(function (r, k) {
        var y = 58 + 66 * k, w = L * m[r[0]] / 100;
        out.push('<text class="lab" x="' + X + '" y="' + y + '" text-anchor="start" ' + ink("fill", r[1]) + ">" + (vi ? r[3] : r[2]) + "</text>");
        out.push(text("lab", X + L, y, vi ? r[5] : r[4], "end"));
        out.push('<rect x="' + X + '" y="' + (y + 8) + '" width="' + L + '" height="22" fill="none" stroke-width="1" ' + ink("stroke", "#9CA3AF") + "/>");
        out.push('<rect x="' + X + '" y="' + (y + 8) + '" width="' + w.toFixed(2) + '" height="22" fill-opacity="0.7" ' + ink("fill", r[1]) + "/>");
      });
      [0, 50, 100].forEach(function (p) { out.push(line(X + L * p / 100, 226, X + L * p / 100, 231, 'class="axis"'), text("num", X + L * p / 100, 244, String(p))); });
      out.push(line(X, 226, X + L, 226, 'class="axis"'), text("lab", W / 2, 262, vi ? "còn lại, phần trăm" : "left, in percent"));
      return out.join("");
    },
  };
})());
