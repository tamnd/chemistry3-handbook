/* T4, chapter 4: the operating window with four sides, three of which move; see figure.yaml. */
chbFigure("hab-window-that-moves", (function () {
  var W = 460, H = 290, FAR = "#1864AB", FAST = "#C2410C", STEEL = "#64748B", ROOM = "#0F766E", HOT = 530, X0 = 46, X1 = 440, Y0 = 246, Y1 = 40;
  function text(x, y, s, side, colour) { return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (side || "middle") + '" style="font-size:12px' + (colour ? ";fill:" + colour : "") + '">' + s + "</text>"; }
  function line(x1, y1, x2, y2, look) { return '<line class="axis" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '" style="' + (look || "") + '"/>'; }
  /* K of one mole of ammonia, with heat capacities that stay at their value at 25 °C (figs/T4/_t4_numbers.py). */
  function K(c) { var k = c + 273.15, a = 298.15, d = 35.06 - 0.5 * 29.12 - 1.5 * 28.82, h = -46110 + d * (k - a), s = 192.45 - 0.5 * 191.61 - 1.5 * 130.68 + d * Math.log(k / a); return Math.exp(-(h - k * s) / (8.314462618 * k)); }
  function needs(want, c) { var y = want / 100; return y / ((1 - y) * (1 - y)) / (K(c) * Math.sqrt(27) / 16); }
  function rests(want, bar) { var a = 0, b = 1200, i, c; for (i = 0; i < 60; i++) { c = (a + b) / 2; if (needs(want, c) < bar) a = c; else b = c; } return (a + b) / 2; }
  function X(c) { return X0 + (X1 - X0) * (c - 300) / 300; }
  function Y(p) { return Y0 - (Y0 - Y1) * p / 450; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { var hot = Math.min(HOT, rests(v.want, v.top)); return { low: needs(v.want, v.cold), hot: hot, say: hot <= v.cold ? "none" : hot - v.cold < 50 ? "narrow" : "open" }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', path = [], room = [], i, c;
      out += text(8, 20, vi ? "áp suất, bar" : "pressure, bar", "start");
      [0, 100, 200, 300, 400].forEach(function (p) { out += line(X0, Y(p), X1, Y(p), "stroke-opacity:" + (p ? 0.2 : 1)) + text(X0 - 6, Y(p) + 4, String(p), "end"); });
      out += line(X0, Y1, X0, Y0);
      [300, 350, 400, 450, 500, 550, 600].forEach(function (n) { out += line(X(n), Y0, X(n), Y0 + 4) + text(X(n), Y0 + 17, String(n)); });
      if (m.hot > v.cold) {
        for (i = 0; i <= 30; i++) { c = v.cold + (m.hot - v.cold) * i / 30; room.push(X(c).toFixed(1) + " " + Y(needs(v.want, c)).toFixed(1)); }
        room.push(X(m.hot).toFixed(1) + " " + Y(v.top).toFixed(1), X(v.cold).toFixed(1) + " " + Y(v.top).toFixed(1));
        out += '<path d="M' + room.join(" L") + ' Z" fill="' + ROOM + '" fill-opacity="0.3" stroke="' + ROOM + '" stroke-width="2.4"/>';
      }
      for (c = 300; c <= 600 && needs(v.want, c) <= 450; c += 2) path.push(X(c).toFixed(1) + " " + Y(needs(v.want, c)).toFixed(1));
      out += '<path d="M' + path.join(" L") + '" fill="none" stroke="' + FAR + '" stroke-width="1.6" stroke-dasharray="6 4"/>';
      out += '<path d="M' + X(v.cold).toFixed(1) + " " + Y0 + " V" + Y1 + '" fill="none" stroke="' + FAST + '" stroke-width="1.6" stroke-dasharray="6 4"/>';
      out += '<path d="M' + X(HOT).toFixed(1) + " " + Y0 + " V" + Y1 + '" fill="none" stroke="' + STEEL + '" stroke-width="1.6" stroke-dasharray="6 4"/>';
      out += '<path d="M' + X0 + " " + Y(v.top).toFixed(1) + " H" + X1 + '" fill="none" stroke="' + STEEL + '" stroke-width="1.6" stroke-dasharray="6 4"/>';
      out += text(Math.max(X(v.cold), X0 + 30), 34, vi ? "nguội hơn: quá chậm" : "colder: too slow", "middle", FAST) + text(X1, 34, vi ? "nóng hơn: hỏng xúc tác" : "hotter: bad for iron", "end", STEEL);
      out += text(X1, 20, vi ? "đường xanh: " + v.want + " % ammonia" : "blue line: " + v.want + " % of ammonia", "end", FAR);
      return out + text((X0 + X1) / 2, Y0 + 35, vi ? "nhiệt độ, °C; các cạnh là số tròn của riêng ta" : "temperature, °C; the sides are round numbers of our own");
    },
  };
})());
