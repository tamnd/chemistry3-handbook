/* P4, chapter 10: starts, carriers and chain length for a lamp that the reader sets. See figure.yaml. The colours are those of the
   volume (figs/P4/_p4.py). */
chbFigure("brighter-lamp", (function () {

  var W = 460, H = 176;

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var root = Math.sqrt(v.light);
      return { starts: v.light, carriers: root, length: 1 / root, each: 200 / root, say: v.light === 1 ? "one" : v.light < 10 ? "some" : "bright" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", k = 16;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      [[36, m.starts, "#B45309", vi ? "khởi đầu" : "starts", 0], [80, m.carriers, "#86198F", vi ? "hạt mang" : "carriers", 2],
        [124, m.length, "#1D4ED8", vi ? "độ dài mạch" : "chain length", 2]].forEach(function (b) {
        out.push('<rect x="120" y="' + (b[0] - 12) + '" width="' + t.f2(k * b[1]) + '" height="24" stroke-width="1" fill-opacity="0.35" ' + ink("stroke", b[2]) + ' fill="' + b[2] + '"/>');
        out.push(text("lab", 112, b[0] + 4, b[3], "end"), text("lab", 120 + k * Math.max(b[1], 1) + 7, b[0] + 4, t.num(b[1], b[4]), "start"));
      });
      out.push(line("axis", 120, 16, 120, 146), line("alt", 120 + k, 16, 120 + k, 146));
      out.push(text("num", 120 + k, 162, vi ? "đèn đầu tiên = 1" : "the first lamp = 1", "middle"));
      return out.join("");
    },
  };
})());
