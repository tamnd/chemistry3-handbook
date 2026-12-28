/* M3, chapter 8: a piece of soft iron with four blocks in a field. See figure.yaml. */
chbFigure("field-moves-walls", (function () {
  var W = 480, H = 280, UP = "#1D4ED8", DOWN = "#B45309", FIELD = "#0F766E", X = 100, WIDE = 280, Y = 44, HIGH = 180;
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
      var a = Math.abs(v.field);
      return { up: 50 + v.field / 2, answer: v.field, say: a === 0 ? "equal" : a < 60 ? "grow" : a < 100 ? "most" : "full" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], x = X, long;
      [m.up, 100 - m.up, m.up, 100 - m.up].forEach(function (s, i) {
        var w = WIDE * s / 200, up = i % 2 === 0, c = up ? UP : DOWN;
        if (w > 0) out.push('<rect x="' + f(x) + '" y="' + Y + '" width="' + f(w) + '" height="' + HIGH + '" style="fill:' + c + ";fill-opacity:0.22;stroke:" + c + ';stroke-width:1.5"/>');
        if (w > 14) out.push(arrow(x + w / 2, Y + HIGH / 2, up, 110, c, 3));
        x += w;
      });
      out.push('<rect x="' + X + '" y="' + Y + '" width="' + WIDE + '" height="' + HIGH + '" class="axis" style="fill:none"/>');
      long = 1.2 * Math.abs(v.field);
      if (long > 9) out.push(arrow(48, Y + HIGH / 2, v.field > 0, long, FIELD, 5));
      out.push(word(48, 26, vi ? "từ trường" : "field"), word(48, Y + HIGH + 24, v.field + " %"));
      out.push(word(X + WIDE / 2, 26, vi ? "mẫu sắt có bốn khối" : "a piece of iron, four blocks"), word(X + WIDE / 2, Y + HIGH + 24, Math.round(m.up) + (vi ? " % hướng lên" : " % up")));
      out.push(word(430, Y + HIGH / 2 - 8, vi ? "đáp ứng" : "answer"), word(430, Y + HIGH / 2 + 14, v.field + " %"));
      return out.join("");
    },
  };
})());
