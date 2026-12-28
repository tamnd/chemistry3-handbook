/* E4, chapter 7: four invented minerals that start with one ratio of strontium, 0.705, and the time that the reader chooses. Half-life of
   rubidium-87 from data/E4/uranium-and-rubidium. The still twin is in figs/E4/e4-07-lines.py. */
chbFigure("the-line-turns", (function () {
  var W = 430, H = 280, X0 = 50, X1 = 352, Y0 = 236, Y1 = 26;
  var L = Math.LN2 / 49.7, START = [0.2, 1, 2, 3];
  var BLUE = "#1D4ED8", GREY = "#6B7280";
  var BG = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
  function f1(q) { return q.toFixed(1); }
  function ink(kind, hex) { return 'style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, at, hex) {
    return '<text class="' + c + '" x="' + f1(x) + '" y="' + f1(y) + '" text-anchor="' + (at || "middle") + '"' + (hex ? " " + ink("fill", hex) : "") + ">" + s + "</text>";
  }
  function line(x1, y1, x2, y2, hex, width, dash) {
    return '<line x1="' + f1(x1) + '" y1="' + f1(y1) + '" x2="' + f1(x2) + '" y2="' + f1(y2) + '" stroke-width="' + width + '" ' + (dash ? 'stroke-dasharray="' + dash + '" ' : "") + ink("stroke", hex) + "/>";
  }
  function dot(x, y, r, hex) { return '<circle cx="' + f1(x) + '" cy="' + f1(y) + '" r="' + r + '" ' + ink("fill", hex) + "/>"; }
  function ring(x, y, r, hex) { return '<circle class="bg" cx="' + f1(x) + '" cy="' + f1(y) + '" r="' + r + '" stroke-width="1.8" ' + ink("stroke", hex) + "/>"; }
  function px(x) { return X0 + (X1 - X0) * x / 3.2; }
  function py(y) { return Y0 + (Y1 - Y0) * (y - 0.68) / 0.24; }
  function slope(t) { return Math.exp(L * t) - 1; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = slope(v.t), x = 3 / (1 + s);
      return { s: s, x: x, y: 0.705 + 3 - x, y0: 0.705, say: v.t === 0 ? "start" : v.t < 1 ? "young" : v.t > 4 ? "old" : "middle" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [BG], end = 0.705 + 3.12 * m.s;
      [0.7, 0.75, 0.8, 0.85, 0.9].forEach(function (k) { out.push(line(X0, py(k), X1, py(k), "#9CA3AF", 0.4), text("num", X0 - 6, py(k) + 4, t.num(k, 2), "end")); });
      out.push(line(X0, Y0, X0, Y1 - 6, "#1a1a1a", 1), line(X0, Y0, X1, Y0, "#1a1a1a", 1));
      [0, 1, 2, 3].forEach(function (k) { out.push(line(px(k), Y0, px(k), Y0 + 4, "#1a1a1a", 1), text("num", px(k), Y0 + 17, t.num(k, 0))); });
      out.push(text("lab", X0 + 4, 13, "⁸⁷Sr/⁸⁶Sr", "start"), text("lab", (X0 + X1) / 2, Y0 + 35, "⁸⁷Rb/⁸⁶Sr"));
      out.push(line(px(0), py(0.705), px(3.12), py(0.705), GREY, 1.2, "4 3"));
      START.forEach(function (a) {
        var x = a / (1 + m.s);
        out.push(line(px(a), py(0.705), px(x), py(0.705 + a - x), GREY, 0.8, "2 3"), ring(px(a), py(0.705), 4, GREY));
      });
      out.push(line(px(0), py(0.705), px(3.12), py(end), BLUE, 2));
      START.forEach(function (a) { var x = a / (1 + m.s); out.push(ring(px(x), py(0.705 + a - x), 4.5, BLUE)); });
      out.push(dot(px(0), py(0.705), 4, "#BE123C"), text("lab", px(0.12), py(0.705) + 18, vi ? "đầu: " + t.num(0.705, 3) : "start: " + t.num(0.705, 3), "start", "#BE123C"));
      if (v.t > 0.35) out.push(text("lab", px(3.12) + 6, py(end) + 4, t.num(v.t, 1) + " Ga", "start", BLUE));
      return out.join("");
    },
  };
})());
