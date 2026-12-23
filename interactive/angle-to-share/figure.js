/* O1, chapter 6: 100 dots of two hands. Those that have a partner of the other hand are pale, and the rest is the excess.
   Right-turning dots are round and left-turning dots are square. See figure.yaml. */
chbFigure("angle-to-share", (function () {
  var W = 440, H = 190, ONE = "#0F6868", OTHER = "#B45309", STEP = 14.5;
  function ink(kind, hex, part) { return kind + ":color-mix(in srgb, " + hex + " " + (part || 78) + "%, var(--" + (part ? "paper, #ffffff" : "ink, #1a1a1a") + "))"; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var x = (100 + v.angle) / 2, e = Math.abs(v.angle);
      return { right: x, left: 100 - x, excess: e, say: e === 0 ? "half" : e === 100 ? "pure" : "some" };
    },
    draw: function (v, m) {
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', pairs = Math.min(m.right, m.left), i, x, y, right, pale, c;
      for (i = 0; i < 100; i++) {
        x = 16 + STEP * Math.floor(i / 5) ;
        y = 60 + STEP * (i % 5);
        right = i < m.right;
        pale = right ? i >= m.right - pairs : i < m.right + pairs;
        c = right ? ONE : OTHER;
        out += right ? '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="5" stroke-width="1.2" style="' + ink("fill", c, pale ? 18 : 85) + ";" + ink("stroke", c) + '"/>' :
          '<rect x="' + (x - 4.4).toFixed(1) + '" y="' + (y - 4.4).toFixed(1) + '" width="8.8" height="8.8" stroke-width="1.2" style="' + ink("fill", c, pale ? 18 : 85) + ";" + ink("stroke", c) + '"/>';
      }
      var a = v.angle / 100 * 60 * Math.PI / 180, cx = 380, cy = 90, r = 46, u = 0.86 * r * Math.sin(a), w = 0.86 * r * Math.cos(a);
      out += '<circle class="line" fill="none" cx="' + cx + '" cy="' + cy + '" r="' + r + '" style="stroke-width:1.2"/>' +
        '<line class="grid" x1="' + cx + '" y1="' + (cy - r) + '" x2="' + cx + '" y2="' + (cy + r) + '"/>' +
        '<line x1="' + (cx - u).toFixed(1) + '" y1="' + (cy + w).toFixed(1) + '" x2="' + (cx + u).toFixed(1) + '" y2="' + (cy - w).toFixed(1) + '" stroke-width="3.5" stroke-linecap="round" style="' + ink("stroke", v.angle < 0 ? OTHER : ONE) + '"/>' +
        '<text class="lab" x="' + cx + '" y="166" text-anchor="middle">' + (v.angle > 0 ? "+" : v.angle < 0 ? "\u2212" : "") + Math.abs(v.angle) + " %</text>";
      out += '<text class="lab" x="10" y="38" text-anchor="start" style="' + ink("fill", ONE) + '">(+) ' + m.right + "</text>" +
        '<text class="lab" x="298" y="38" text-anchor="end" style="' + ink("fill", OTHER) + '">(\u2212) ' + m.left + "</text>";
      return out;
    },
  };
})());
