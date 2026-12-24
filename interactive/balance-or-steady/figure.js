/* P4, chapter 6: three flows and the constant of the whole; see figure.yaml. The colours are those of the volume (figs/P4/_p4.py). */
chbFigure("balance-or-steady", (function () {

  var W = 470, H = 226, A = "#1D4ED8", HID = "#86198F", C = "#B45309", ON = "#0F6868", HOME = "#BE123C";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, hex) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (hex ? " " + ink("fill", hex) : "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function dot(x, y, r, hex) { return '<circle r="' + r + '" ' + ink("fill", hex) + ' cx="' + x.toFixed(2) + '" cy="' + y.toFixed(2) + '"/>'; }
  // a broad arrow from x0 to x1; its width is the part of the flow
  function flow(x0, x1, y, part, hex) {
    var h = 9 * part, s = x1 > x0 ? 1 : -1, n = x1 - 11 * s, p = [[x0, y - h], [n, y - h], [n, y - h - 4], [x1, y], [n, y + h + 4], [n, y + h], [x0, y + h]];
    return '<polygon ' + ink("fill", hex) + ' points="' + p.map(function (q) { return q[0].toFixed(1) + "," + q[1].toFixed(1); }).join(" ") + '"/>';
  }
  var L = 296, E = 452, T = 26, B = 178;
  function X(u) { return L + (E - L) * (u + 1) / 4; }
  function Y(u) { return B - (B - T) * (u + 2.2) / 2.6; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var km = Math.pow(10, v.x), back = 100 * km / (km + 10);
      return { back: back, whole: 10 / (km + 10), short: 10 / km, say: back < 10 ? "first" : back < 95.2 ? "between" : "balance" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", b = m.back / 100, pts = [], i, u;
      out.push(dot(22, 100, 10, A), '<polygon ' + ink("fill", HID) + ' points="112,86 126,100 112,114 98,100"/>', '<rect x="204" y="91" width="18" height="18" ' + ink("fill", C) + "/>");
      out.push(text("lab", 22, 130, "A"), text("lab", 112, 134, "B"), text("lab", 213, 130, "C"));
      out.push(flow(38, 92, 84, 1, ON), flow(92, 38, 116, b, HOME), flow(132, 196, 100, 1 - b, C));
      out.push(text("lab", 65, 58, vi ? "100 mở ra" : "100 open", "middle", ON), text("lab", 65, 156, t.num(m.back, 0) + (vi ? " quay về" : " go back"), "middle", HOME));
      out.push(text("lab", 166, 72, t.num(100 - m.back, 0) + (vi ? " đi tiếp" : " go on"), "middle", C));
      [-1, 0, 1, 2, 3].forEach(function (q) { if (q > -1) out.push(line("grid", X(q), T, X(q), B)); out.push(text("num", X(q), B + 14, t.num(Math.pow(10, q), q < 0 ? 1 : 0))); });
      [-2, -1, 0].forEach(function (q) { out.push(line("grid", L, Y(q), E, Y(q)), text("num", L - 6, Y(q) + 3.5, t.num(Math.pow(10, q), -q), "end")); });
      out.push(line("axis", L, B, E + 8, B), line("axis", L, B, L, T - 8));
      out.push(text("lab", E + 8, B + 31, vi ? "đường về, 1/s" : "way back, 1/s", "end"), text("lab", L + 6, T - 10, vi ? "hằng số toàn phần, 1/s" : "constant of the whole, 1/s", "start"));
      out.push(line("alt", X(0.6), Y(0.4), X(3), Y(-2)));
      for (i = 0; i <= 80; i++) { u = -1 + i / 20; pts.push(t.f2(X(u)) + "," + t.f2(Y(1 - Math.log(Math.pow(10, u) + 10) / Math.LN10))); }
      out.push('<polyline fill="none" stroke-width="2" ' + ink("stroke", A) + ' points="' + pts.join(" ") + '"/>');
      out.push(dot(X(v.x), Y(Math.log(m.whole) / Math.LN10), 5, HID));
      return out.join("");
    },
  };
})());
