/* E4, chapter 4: a rising rock and the start of melting of the dry mantle; see figure.yaml. */
chbFigure("pressure-holds-it-solid", (function () {
  var W = 460, H = 270, ROCK = "#5B8C2A", DRY = "#3E4A6B", ME = "#C4570C";
  function text(c, x, y, s, anchor, hex) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (hex ? ' style="fill:' + hex + '"' : "") + ">" + s + "</text>"; }
  function ink(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function line(a, b, c, d, hex, wide, dash) {
    return '<path d="M' + a.toFixed(1) + " " + b.toFixed(1) + "L" + c.toFixed(1) + " " + d.toFixed(1) + '" style="fill:none;stroke:' + hex + ";stroke-width:" + (wide || 1) + (dash ? ";stroke-dasharray:5 4" : "") + '"/>';
  }
  function curve(points, hex, wide, dash) {
    return '<path d="M' + points.map(function (p) { return p[0].toFixed(1) + " " + p[1].toFixed(1); }).join("L") + '" style="fill:none;stroke:' + hex + ";stroke-width:" + wide + (dash ? ";stroke-dasharray:5 4" : "") + '"/>';
  }
  function start(km) { var p = 3300 * 9.80665 * km * 1000 / 1e9; return 1120.661 + 132.899 * p - 5.104 * p * p; }
  function px(c) { return 46 + 0.58 * (c - 1100); }
  function py(km) { return 44 + 1.7 * km; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = v.top + 0.5 * v.depth, s = start(v.depth);
      return { rock: r, start: s, say: Math.abs(r - s) <= 5 ? "begins" : r < s ? "solid" : "melts" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', i, a = [], cross = 0, x = px(m.rock), y = py(v.depth);
      for (i = 0; i <= 60; i++) a.push([px(start(2 * i)), py(2 * i)]);
      for (i = 0; i < 1200; i++) if (v.top + 0.05 * i > start(0.1 * i)) cross = 0.1 * i;
      out += '<path d="M' + a.map(function (p) { return p[0].toFixed(1) + " " + p[1].toFixed(1); }).join("L") + "L" + px(1600) + " " + py(120) + "L" + px(1600) + " " + py(0) + 'Z" style="fill:' + ME + ';fill-opacity:.1"/>';
      for (i = 1100; i <= 1600; i += 100) out += line(px(i), 40, px(i), 44, "var(--ink, #1a1a1a)", 1) + text("num", px(i), 35, "" + i);
      for (i = 0; i <= 120; i += 20) out += line(42, py(i), 46, py(i), "var(--ink, #1a1a1a)", 1) + text("num", 38, py(i) + 4, "" + i, "end");
      out += line(46, 44, 340, 44, "var(--ink, #1a1a1a)", 1.2) + line(46, 44, 46, py(120), "var(--ink, #1a1a1a)", 1.2);
      out += text("lab", 193, 18, vi ? "nhiệt độ, °C" : "temperature in °C") + text("lab", 6, 266, vi ? "độ sâu, km" : "depth in km", "start");
      out += curve(a, ink(DRY), 2.8) + line(px(v.top), py(0), px(v.top + cross / 2), py(cross), ink(ROCK), 2, true) + line(px(v.top + cross / 2), py(cross), px(v.top + 60), py(120), ink(ROCK), 2.8);
      out += text("lab", 58, py(84), vi ? "bắt đầu nóng chảy," : "start of melting,", "start", ink(DRY)) + text("lab", 58, py(84) + 14, vi ? "lớp manti khô" : "dry mantle", "start", ink(DRY));
      out += line(46, y, 336, y, "var(--rule, #9aa3af)", 1, true);
      out += '<rect x="' + (px(m.start) - 4).toFixed(1) + '" y="' + (y - 4).toFixed(1) + '" width="8" height="8" style="fill:' + ink(DRY) + '"/><circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="6.5" style="fill:' + ink(m.say === "solid" ? ROCK : ME) + ';stroke:var(--ink, #1a1a1a);stroke-width:1.4"/>';
      // right: the rock under the microscope, with the corners between its grains
      var X = 402, Y = 116, s = 24, wet = m.say === "solid" ? 0 : m.say === "begins" ? 3 : Math.min(8, 4 + (m.rock - m.start) / 40), k, q, d = Math.sqrt(3) * s / 2;
      out += '<circle cx="' + X + '" cy="' + Y + '" r="48" style="fill:' + ink(ROCK) + ';fill-opacity:.35;stroke:var(--ink, #1a1a1a);stroke-width:1.6"/>';
      for (k = 0; k < 6; k++) {
        var u = Math.PI / 3 * k + Math.PI / 6, w = u + Math.PI / 3, r = 47;
        out += line(X + s * Math.cos(u), Y + s * Math.sin(u), X + s * Math.cos(w), Y + s * Math.sin(w), ink(ROCK), 1.6) + line(X + s * Math.cos(u), Y + s * Math.sin(u), X + r * Math.cos(u), Y + r * Math.sin(u), ink(ROCK), 1.6);
        if (wet) {
          q = [0, 1, 2].map(function (j) { var h = u + 2 * Math.PI / 3 * j; return [X + s * Math.cos(u) + wet * Math.cos(h), Y + s * Math.sin(u) + wet * Math.sin(h)]; });
          out += '<path d="M' + q.map(function (p) { return p[0].toFixed(1) + " " + p[1].toFixed(1); }).join("L") + 'Z" style="fill:' + ink(ME) + '"/>';
        }
      }
      out += text("lab", X, 58, vi ? "các hạt" : "its grains") + text("lab", X, 182, wet ? (vi ? "màng nóng chảy" : "films of melt") : (vi ? "không nóng chảy" : "no melt"));
      return out + text("num", 336, 266, vi ? "tính theo Hirschmann 2000" : "computed after Hirschmann 2000", "end");
    }
  };
})());
