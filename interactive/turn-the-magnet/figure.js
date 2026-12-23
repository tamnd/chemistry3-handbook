/* Q1, chapter 6: a magnet turned by an angle, the state at half the angle, and the two shares; see figure.yaml. */
chbFigure("turn-the-magnet", (function () {
  var W = 460, H = 235, RED = "#BE123C", PURPLE = "#6D28D9";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function arrow(x1, y1, x2, y2, hex, w) {
    var a = Math.atan2(y2 - y1, x2 - x1), n = 4 + 2 * w, p = function (s) { return (x2 - n * Math.cos(a + s)).toFixed(2) + "," + (y2 - n * Math.sin(a + s)).toFixed(2); };
    return line("", x1, y1, x2 - 0.6 * n * Math.cos(a), y2 - 0.6 * n * Math.sin(a), ' stroke-width="' + w + '" ' + ink("stroke", hex)) +
      '<polygon ' + ink("fill", hex) + ' points="' + x2.toFixed(2) + "," + y2.toFixed(2) + " " + p(0.42) + " " + p(-0.42) + '"/>';
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = v.angle * Math.PI / 180, up = 100 * Math.pow(Math.cos(a / 2), 2);
      return { up: up, down: 100 - up, mean: Math.cos(a), say: v.angle < 0.5 ? "same" : v.angle > 179.5 ? "none" : Math.abs(v.angle - 90) < 0.5 ? "half" : v.angle < 90 ? "most" : "few" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", a = v.angle * Math.PI / 180, b = a / 2, out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', i, x, h;
      out += '<circle fill="none" class="grid" cx="80" cy="110" r="66"/>' + line("axis", 80, 110, 80, 44) + text("num", 80, 38, "z");
      out += arrow(80, 110, 80 + 66 * Math.sin(a), 110 - 66 * Math.cos(a), RED, 2.4);
      out += text("num", 80, 222, vi ? "nam châm trong phòng" : "the magnet in the room");
      out += '<path fill="none" class="grid" d="M325 176 A130 130 0 0 0 195 46"/>' + line("axis", 195, 176, 325, 176) + line("axis", 195, 176, 195, 46);
      out += text("num", 325, 191, vi ? "lên" : "up") + text("num", 195, 39, vi ? "xuống" : "down");
      x = 195 + 130 * Math.cos(b); h = 176 - 130 * Math.sin(b);
      out += line("tick", x, h, x, 176, ' stroke-dasharray="2 3"') + line("tick", x, h, 195, h, ' stroke-dasharray="2 3"') + arrow(195, 176, x, h, PURPLE, 2.4);
      out += text("num", 260, 222, vi ? "trạng thái trên giấy" : "the state on paper");
      out += line("axis", 356, 176, 452, 176);
      for (i = 0; i < 2; i++) {
        h = 1.2 * (i ? m.down : m.up); x = 366 + 44 * i;
        out += '<rect fill-opacity="0.55" ' + ink("fill", PURPLE) + ' x="' + x + '" y="' + t.f2(176 - h) + '" width="32" height="' + t.f2(h) + '"/>';
        out += text("num", x + 16, 171 - h, (i ? m.down : m.up).toFixed(0) + "%") + text("num", x + 16, 191, i ? (vi ? "xuống" : "down") : (vi ? "lên" : "up"));
      }
      return out + text("num", 404, 222, vi ? "các phần" : "the shares");
    },
  };
})());
