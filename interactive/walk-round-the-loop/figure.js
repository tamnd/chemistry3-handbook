/* M3, chapter 8: one round of the loop of a hard magnet, with the domains at each place. See figure.yaml. */
chbFigure("walk-round-the-loop", (function () {
  var W = 480, H = 300, JS = 1.25, HC = 900, WW = 150, END = 1500, UP = "#1D4ED8", DOWN = "#B45309", LOOP = "#7C3AED", X0 = 44, WIDE = 250, Y0 = 34, HIGH = 210;
  function at(way) {
    var down = way <= 50, h = down ? END - 60 * way : -END + 60 * (way - 50);
    return { h: h, j: JS * Math.tanh((h + (down ? HC : -HC)) / WW), down: down };
  }
  function px(h) { return X0 + WIDE * (h + END) / (2 * END); }
  function py(j) { return Y0 + HIGH * (1.5 - j) / 3; }
  function word(x, y, s, side, style) { return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + (side || "middle") + '" style="' + (style || "") + '">' + s + "</text>"; }
  function arrow(x, y, up, long, colour, wide) {
    var s = up ? 1 : -1, tip = y - s * long / 2;
    return '<path d="M' + f(x) + " " + f(y + s * long / 2) + "L" + f(x) + " " + f(tip + s * 5) + '" style="fill:none;stroke:' + colour + ";stroke-width:" + wide + '"/><path d="M' + f(x) + " " + f(tip) + "L" +
      f(x - 4.5) + " " + f(tip + s * 8) + "L" + f(x + 4.5) + " " + f(tip + s * 8) + 'Z" style="fill:' + colour + ';stroke:none"/>';
  }
  function f(x) { return String(Math.round(x * 100) / 100); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = at(v.way), u = p.j / JS, s;
      if (p.down) s = p.h > 0 ? "full" : u > 0.9 ? "keeps" : u > -0.9 ? "turns" : "other";
      else s = p.h < 0 ? "other" : u < -0.9 ? "keepsdown" : u < 0.9 ? "back" : "full";
      return { field: p.h, answer: p.j, up: 50 * (1 + u), say: s };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], d = [], k, p, x = 330;
      out.push('<rect x="' + X0 + '" y="' + Y0 + '" width="' + WIDE + '" height="' + HIGH + '" class="axis" style="fill:none"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + py(0) + '" x2="' + (X0 + WIDE) + '" y2="' + py(0) + '"/>', '<line class="axis" x1="' + px(0) + '" y1="' + Y0 + '" x2="' + px(0) + '" y2="' + (Y0 + HIGH) + '"/>');
      for (k = 0; k <= 200; k += 1) { p = at(k / 2); d.push((k ? "L" : "M") + f(px(p.h)) + " " + f(py(p.j))); }
      out.push('<path d="' + d.join("") + 'Z" style="fill:' + LOOP + ";fill-opacity:0.12;stroke:" + LOOP + ';stroke-width:2.5"/>');
      [-1, 0, 1].forEach(function (j) { out.push(word(X0 - 6, f(py(j) + 5), j < 0 ? "−1" : String(j), "end")); });
      [-1000, 0, 1000].forEach(function (h) { out.push(word(f(px(h)), Y0 + HIGH + 18, h < 0 ? "−1000" : String(h))); });
      out.push(word(X0, 22, vi ? "đáp ứng, T" : "answer, T", "start"), word(X0 + WIDE / 2, Y0 + HIGH + 42, vi ? "từ trường, kA/m" : "field, kA/m"));
      out.push('<circle cx="' + f(px(m.field)) + '" cy="' + f(py(m.answer)) + '" r="7" style="fill:#B91C1C;stroke:#B91C1C"/>');
      [m.up, 100 - m.up, m.up, 100 - m.up].forEach(function (s, i) {
        var w = 130 * s / 200, up = i % 2 === 0, c = up ? UP : DOWN;
        if (w > 0.4) out.push('<rect x="' + f(x) + '" y="70" width="' + f(w) + '" height="110" style="fill:' + c + ";fill-opacity:0.22;stroke:" + c + ';stroke-width:1.5"/>');
        if (w > 12) out.push(arrow(x + w / 2, 125, up, 74, c, 3));
        x += w;
      });
      out.push('<rect x="330" y="70" width="130" height="110" class="axis" style="fill:none"/>');
      out.push(word(395, 56, vi ? "các đômen" : "the domains"), word(395, 204, Math.round(m.up) + (vi ? " % hướng lên" : " % up")));
      return out.join("");
    },
  };
})());
